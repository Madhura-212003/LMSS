const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),ts=require('typescript'),React=require('react');
const {renderToStaticMarkup}=require('react-dom/server');
const compile=path=>ts.transpileModule(fs.readFileSync(path,'utf8'),{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022,jsx:ts.JsxEmit.ReactJSX}}).outputText;
const exportsObject={};
new Function('require','exports',compile('app/feature-shared.tsx'))(name=>name==='./Locale'?{Localized:({children})=>children}:name==='./WorkflowGuide'?{FormGuide:()=>null}:require(name),exportsObject);
test('course-scoped attachment inputs are enabled and explain the next action',()=>{
 const html=renderToStaticMarkup(React.createElement(exportsObject.FileInput,{api:()=>{},courseId:42,onChange:()=>{}}));
 assert.match(html,/Choose a file/);
 assert.doesNotMatch(html,/Choose a course first/);
 assert.doesNotMatch(html,/disabled=""/);
});
test('attachments without a course explain why selection is disabled',()=>{
 const html=renderToStaticMarkup(React.createElement(exportsObject.FileInput,{api:()=>{},courseId:0,onChange:()=>{}}));
 assert.match(html,/Choose a course first to enable attachments/);
 assert.match(html,/disabled=""/);
});
test('a production build cannot overwrite a running development artifact directory',()=>{
 function load(env){
  const exported={};
  new Function('exports','process',compile('next.config.ts'))(exported,{env:{NODE_ENV:env}});
  return exported.default;
 }
 assert.notEqual(load('development').distDir,load('production').distDir);
 assert.equal(load('production').distDir,'.next');
 assert.equal(load('production').output,'standalone');
});
