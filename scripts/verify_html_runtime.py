#!/usr/bin/env python3
"""Gate 4: Node runtime matrix (5 pages x 10 styles x 4 viewports) and six Canvas engines."""
import json,re,subprocess,sys,tempfile
from pathlib import Path

def verify(html_path):
    html=Path(html_path).read_text(encoding="utf-8")
    errors=[]
    defined=set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:",html))
    defined.update(re.findall(r"setProperty\(['\"](--[a-zA-Z0-9_-]+)['\"]",html))
    used=set(re.findall(r"var\((--[a-zA-Z0-9_-]+)",html))
    undef=sorted(used-defined)
    if undef: errors.append(f"Undefined CSS variables: {undef}")
    if len(used)!=17: errors.append(f"Expected 17 semantic UI/style CSS variables, found {len(used)}.")
    mdata=re.search(r'<script id="appData" type="application/json">(.*?)</script>',html,re.S)
    blocks=re.findall(r'<script(?:\s+[^>]*)?>(.*?)</script>',html,re.S)
    if not mdata or len(blocks)<2:
        errors.append("Missing appData or main runtime script.")
    else:
        app_json=mdata.group(1); main_js=blocks[-1]
        harness = r"""
const appDataText=__APPDATA__;
const listeners={},stats={drawCalls:0,canvasContexts:0};let lastCanvas=null;
const ctx=new Proxy({createLinearGradient(){return {addColorStop(){}};}},{
 get(target,key){if(key in target)return target[key];if(typeof key==='string')return (...args)=>{stats.drawCalls++;};return undefined;},
 set(target,key,value){target[key]=value;return true;}
});
function mkEl(id){
 const el={id,textContent:id==='appData'?appDataText:'',innerHTML:'',value:'',dataset:{},
 style:{_p:{},setProperty(k,v){this._p[k]=v;}},
 classList:{_s:new Set(),toggle(k,v){if(v===undefined){this._s.has(k)?this._s.delete(k):this._s.add(k);}else{v?this._s.add(k):this._s.delete(k);}},add(k){this._s.add(k);},remove(k){this._s.delete(k);},contains(k){return this._s.has(k);}},
 addEventListener(ev,fn){(listeners[id+':'+ev]=listeners[id+':'+ev]||[]).push(fn);},
 querySelector(){return null;},querySelectorAll(){return [];},closest(){return null;},setAttribute(){},appendChild(){},select(){},remove(){},
 getBoundingClientRect(){return {left:0,top:0,width:780,height:360};}};
 if(id==='atlasLiveCanvas'){lastCanvas=el;el.getContext=(type)=>{if(type==='2d'){stats.canvasContexts++;return ctx;}return null;};el.width=780;el.height=360;}
 return el;
}
const els={appData:mkEl('appData'),styleSelect:mkEl('styleSelect'),stageRoot:mkEl('stageRoot'),vpInner:mkEl('vpInner'),nav:mkEl('nav'),toast:mkEl('toast'),body:mkEl('body')};
global.document={getElementById(id){return els[id]||mkEl(id);},querySelectorAll(){return [];},
 addEventListener(ev,fn){(listeners['doc:'+ev]=listeners['doc:'+ev]||[]).push(fn);},
 createElement(){return mkEl('tmp');},createElementNS(){return mkEl('ns');},body:els.body,execCommand(){}};
global.window={scrollTo(){}};global.performance={now:()=>0};
global.setTimeout=()=>0;global.clearTimeout=()=>{};global.setInterval=()=>0;global.clearInterval=()=>{};
__MAINJS__
const RAW=JSON.parse(appDataText),clickHandlers=listeners['doc:click']||[],changeHandlers=listeners['styleSelect:change']||[],inputHandlers=listeners['doc:input']||[];
function clickWith(attrs){
 const target={textContent:attrs.text||'',dataset:attrs,closest(sel){
  if(sel==='#vpGroup'&&attrs.vp)return {};
  const m=sel.match(/^\[data-([a-z]+)\]$/);if(m&&attrs[m[1]]!==undefined)return target;return null;
 }};
 for(const fn of clickHandlers)fn({target});
}
const report={status:'PASS',pagesChecked:0,stylesChecked:0,viewportsChecked:0,styleViewportPairs:0,
 pageStyleViewportCombinations:0,atlasPagesChecked:0,canvasContexts:0,canvasDrawCalls:0,
 drawerChecks:0,spokenChecks:0,chartTypes:[],errors:[]};
try{
 if(RAW.styles.length!==10)throw new Error('Expected 10 styles');
 if(RAW.atlasPages.length!==6)throw new Error('Expected 6 atlas chart pages');
 for(const st of RAW.styles){
  els.styleSelect.value=st.id;for(const fn of changeHandlers)fn({target:els.styleSelect});report.stylesChecked++;
  if(els.stageRoot.style._p['--s-bg']!==st.bg)throw new Error('Style token mismatch '+st.id);
  for(const vp of ['pc','tablet','phone','a4']){
   clickWith({vp,text:vp});if(els.stageRoot.dataset.vp!==vp)throw new Error('Viewport mismatch '+vp);
   report.viewportsChecked++;report.styleViewportPairs++;
   for(const pg of ['overview','pipeline','subchains','principles','spoken']){
    clickWith({page:pg});
    if(!els.vpInner.innerHTML||els.vpInner.innerHTML.length<100)throw new Error('Blank page '+pg);
    report.pagesChecked++;report.pageStyleViewportCombinations++;
    if(pg==='pipeline'){
     clickWith({act:'toggle-drawer'});
     if(els.vpInner.innerHTML.includes('class="drawer hidden"'))throw new Error('Drawer did not open');
     report.drawerChecks++;
    }
    if(pg==='principles'){
     for(let i=0;i<RAW.atlasPages.length;i++){
      const before=stats.drawCalls,ctxBefore=stats.canvasContexts;
      clickWith({apage:String(i)});
      if(!lastCanvas||typeof lastCanvas.getContext!=='function')throw new Error('Canvas not initialized '+i);
      if(typeof lastCanvas.onclick!=='function'||typeof lastCanvas.onmousemove!=='function'||typeof lastCanvas.onmouseleave!=='function')throw new Error('Canvas interaction handlers missing '+i);
      if(stats.drawCalls<=before||stats.canvasContexts<=ctxBefore)throw new Error('Canvas draw assertion failed '+i);
      lastCanvas.onmousemove({clientX:120,clientY:120});lastCanvas.onclick({clientX:120,clientY:120});lastCanvas.onmouseleave();
      report.atlasPagesChecked++;if(!report.chartTypes.includes(RAW.atlasPages[i].canvasChart.type))report.chartTypes.push(RAW.atlasPages[i].canvasChart.type);
     }
    }
    if(pg==='spoken'){
     for(const s of ['08 完整口播正文','销售漏斗层级定位','账号发布节奏与波浪点位'])if(!els.vpInner.innerHTML.includes(s))throw new Error('Missing spoken section '+s);
     clickWith({wpt:'S'});if(!els.vpInner.innerHTML.includes('S 搜索长尾回访'))throw new Error('S point not handled');
     clickWith({ftier:'3'});if(!els.vpInner.innerHTML.includes('L4 咨询承接'))throw new Error('Funnel L4 not handled');
     clickWith({spview:'edit'});
     const count=(els.vpInner.innerHTML.match(/contenteditable="true"/g)||[]).length;
     if(count!==10)throw new Error('Expected 10 editable fields, got '+count);
     const target={dataset:{fkey:'f08'},innerText:'V10_RUNTIME_EDIT_TEST',closest(sel){return sel==='[data-fkey]'?this:null;}};
     for(const fn of inputHandlers)fn({target});
     clickWith({spview:'board'});if(!els.vpInner.innerHTML.includes('V10_RUNTIME_EDIT_TEST'))throw new Error('Edit did not sync to board');
     clickWith({spview:'edit'});clickWith({act:'reset-spoken'});clickWith({spview:'board'});
     report.spokenChecks++;
    }
   }
  }
 }
 report.canvasContexts=stats.canvasContexts;report.canvasDrawCalls=stats.drawCalls;
 const chartTypes=['slope_dumbbell','ribbon_pipeline','fault_topology','quadrant_matrix','stack_arch','gantt_ramp'];
 if(report.pageStyleViewportCombinations!==200)throw new Error('Expected 200 page/style/viewport combinations');
 if(report.atlasPagesChecked!==240)throw new Error('Expected 240 chart renders (6 x 10 x 4), got '+report.atlasPagesChecked);
 if(chartTypes.some(x=>!report.chartTypes.includes(x)))throw new Error('One or more Canvas chart engines were not exercised');
 if(report.canvasContexts<240||report.canvasDrawCalls<240)throw new Error('Canvas draw assertion failed');
}catch(e){report.status='FAIL';report.errors.push(String(e.stack||e));}
console.log(JSON.stringify(report,null,2));
"""
        harness=harness.replace("__APPDATA__",json.dumps(app_json)).replace("__MAINJS__",main_js)
        with tempfile.NamedTemporaryFile("w",suffix=".js",delete=False,encoding="utf-8") as tf:
            tf.write(harness);tmp=Path(tf.name)
        try: result=subprocess.run(["node",str(tmp)],capture_output=True,text=True,timeout=90)
        finally: tmp.unlink(missing_ok=True)
        if result.returncode: errors.append("Node runtime failed: "+(result.stderr.strip() or result.stdout.strip()))
        else:
            try:
                report=json.loads(result.stdout)
                if report.get("status")!="PASS": errors.extend(report.get("errors",["Node matrix failed"]))
                else: print(json.dumps({"status":"PASS","report":report},ensure_ascii=False,indent=2))
            except json.JSONDecodeError: errors.append("Node runtime returned non-JSON output.")
    if mdata:
        app=json.loads(mdata.group(1)); atlas=json.dumps(app.get("atlasPages",[]),ensure_ascii=False)
        ts=re.findall(r"\b\d{2}:\d{2}\s*[–\-—]\s*\d{2}:\d{2}\b",atlas)
        if ts: errors.append(f"Raw timestamps leaked into 04: {ts[:5]}")
        types=[p.get("canvasChart",{}).get("type") for p in app.get("atlasPages",[])]
        if len(types)!=6 or len(set(types))!=6: errors.append(f"04 must use six distinct Canvas chart types: {types}")
    if errors:
        result={"status":"FAIL","errors":errors}
    else:
        result={"status":"PASS","css_variables_checked":len(used),"undefined_variables":[],"atlas_chart_types":6}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return result

if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: python3 verify_html_runtime.py <output.html>");sys.exit(2)
    outcome=verify(sys.argv[1])
    sys.exit(0 if outcome.get("status")=="PASS" else 1)
