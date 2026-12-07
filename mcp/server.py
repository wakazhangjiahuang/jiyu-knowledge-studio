#!/usr/bin/env python3
"""Read-only Jiyu V8 MCP server over line-delimited stdio (Python standard library)."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from read_kb import KnowledgeBase, document
from workbench_handoff import prepare_handoff

VERSIONS = ('2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05')
PAGES = 'https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/'
ANNOTATIONS = {'readOnlyHint': True, 'destructiveHint': False, 'idempotentHint': True}


def definition(name, description, key, prop):
    return {'name': name, 'description': description, 'annotations': ANNOTATIONS,
            'inputSchema': {'type':'object', 'properties':{key:prop}, 'required':[key], 'additionalProperties':False}}


TOOLS = [
    definition('search_assets', 'Search the public V8 archive by ID, title or source ID.', 'query', {'type':'string','maxLength':120}),
    definition('get_asset', 'Return the archive and hash-verified knowledge data for an asset ID.', 'asset_id', {'type':'string','maxLength':80}),
    definition('validate_spoken_handoff', 'Check a ten-field browser draft and return a Skill result for re-import.', 'payload', {'type':'object'}),
]


def call(kb, name, args):
    if name == 'validate_spoken_handoff':
        return prepare_handoff(args['payload'])
    index = document(kb.read('archives/asset-index.json'))['assets']
    if name == 'search_assets':
        query = args['query']
        if not isinstance(query, str) or len(query) > 120:
            raise ValueError('query must be a string of at most 120 characters')
        return {'assets': [item | {'url':PAGES + item['archive']} for item in index if
                query.strip().casefold() in ' '.join(item.get(key, '') for key in ('id','title','source_id')).casefold()]}
    item = next((row for row in index if row['id'] == args['asset_id']), None)
    if not item:
        raise ValueError('Unknown archive asset ID')
    result = {'asset': item, 'url': PAGES + item['archive']}
    if item['id'] == 'sp01':
        result['knowledge_ir'] = document(kb.read('corpus_evals/ss27_ir_gold.json'))
        result['spoken_card'] = document(kb.read('corpus_evals/ss27_spoken_gold.json'))
    return result


def send(value):
    sys.stdout.write(json.dumps(value, ensure_ascii=False, separators=(',',':')) + '\n')
    sys.stdout.flush()


def envelope(item, key, value):
    send({'jsonrpc':'2.0','id':item,key:value})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true', help='Verify GitHub Raw content against the published manifest')
    args = parser.parse_args()
    try:
        kb = KnowledgeBase(online=args.online)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f'知识库初始化失败：{error}\n')
    for line in sys.stdin.buffer:
        try:
            if len(line) > 2_000_000:
                raise ValueError('request too large')
            message = json.loads(line)
        except (ValueError, UnicodeError):
            envelope(None,'error',{'code':-32700,'message':'Invalid JSON message'}); continue
        if not isinstance(message, dict) or message.get('jsonrpc') != '2.0' or not isinstance(message.get('method'), str):
            envelope(None,'error',{'code':-32600,'message':'Invalid Request'}); continue
        if 'id' not in message:
            continue  # MCP notifications have no response, including notifications/initialized.
        request_id, method = message['id'], message['method']
        params = message.get('params', {})
        if not isinstance(params, dict):
            envelope(request_id,'error',{'code':-32602,'message':'Invalid params'}); continue
        if method == 'initialize':
            proposed = params.get('protocolVersion')
            result = {'protocolVersion': proposed if proposed in VERSIONS else VERSIONS[0],
                      'capabilities': {'tools': {'listChanged': False}}, 'serverInfo': {'name':'jiyu-knowledge-studio','version':'8.0.0'}}
        elif method == 'ping':
            result = {}
        elif method == 'tools/list':
            result = {'tools': TOOLS}
        elif method == 'tools/call':
            tool = next((tool for tool in TOOLS if tool['name'] == params.get('name')), None)
            if not tool:
                envelope(request_id,'error',{'code':-32602,'message':'Unknown tool'}); continue
            params_args = params.get('arguments')
            if not isinstance(params_args, dict) or set(params_args) != set(tool['inputSchema']['required']):
                envelope(request_id,'error',{'code':-32602,'message':'Invalid tool arguments'}); continue
            try:
                answer = call(kb,tool['name'],params_args)
                result = {'content':[{'type':'text','text':json.dumps(answer,ensure_ascii=False)}], 'structuredContent':answer}
            except (KeyError, ValueError, TypeError, OSError) as error:
                result = {'content':[{'type':'text','text':str(error)}], 'isError':True}
        else:
            envelope(request_id,'error',{'code':-32601,'message':'Method not found'}); continue
        envelope(request_id,'result',result)


if __name__ == '__main__':
    main()
