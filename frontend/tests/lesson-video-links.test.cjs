const {test}=require('node:test');
const assert=require('node:assert/strict'),fs=require('node:fs'),ts=require('typescript'),React=require('react');
const {renderToStaticMarkup}=require('react-dom/server');
const exported={};
new Function('require','exports',ts.transpileModule(fs.readFileSync('app/LessonBody.tsx','utf8'),{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022,jsx:ts.JsxEmit.ReactJSX}}).outputText)(require,exported);
test('lesson videos embed in place while preserving text and punctuation',()=>{
 const html=renderToStaticMarkup(React.createElement(exported.default,{text:'Read first. https://youtu.be/kZzoVCmUyKg. Then practise.'}));
 assert.match(html,/src="https:\/\/www.youtube.com\/embed\/kZzoVCmUyKg\?playsinline=1&amp;rel=0"/);
 assert.match(html,/referrerPolicy="strict-origin-when-cross-origin"/i);assert.doesNotMatch(html,/<a /);assert.doesNotMatch(html,/autoplay=1/);
 assert.match(html,/Read first/);assert.match(html,/Then practise/);
});
test('fake hosts, non-video links and executable HTML never become lesson video links',()=>{
 for(const url of ['javascript:alert(1)','http://youtube.com/watch?v=kZzoVCmUyKg','https://youtube.com.evil.test/watch?v=kZzoVCmUyKg','https://youtube.com@evil.test/watch?v=kZzoVCmUyKg','https://www.youtube.com/channel/example'])assert.equal(exported.youtubeVideoURL(url),null);
 const html=renderToStaticMarkup(React.createElement(exported.default,{text:'<script>alert(1)</script> https://youtube.com.evil.test/watch?v=kZzoVCmUyKg'}));
 assert.doesNotMatch(html,/<iframe/);assert.doesNotMatch(html,/<script>/);assert.match(html,/&lt;script&gt;/);
});
