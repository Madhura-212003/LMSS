const {test}=require('node:test');
const assert=require('node:assert/strict'),fs=require('node:fs'),ts=require('typescript');
const cache={};
function load(name){
 if(cache[name])return cache[name];
 const exported={};cache[name]=exported;
 const code=ts.transpileModule(fs.readFileSync('app/'+name+'.ts','utf8'),{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
 new Function('require','exports',code)(path=>load(path.replace('./','')),exported);return exported;
}
const {modules}=load('modules'),{getWorkflowGuide}=load('workflow-guidance'),{tabsFor}=load('role-navigation');
const caps={Admin:['course_manage','roster_manage','content_write','content_review','classroom_manage','assessment_write','mark','teaching_read','translate','translation_review','library_manage','staff_assign','lecture_manage','path_manage','tutor_review','tutor_policy','glossary_manage'],Coordinator:['course_manage','roster_manage','classroom_manage','teaching_read','staff_assign','lecture_manage','path_manage','tutor_review','tutor_policy','translate','translation_review','glossary_manage'],Teacher:['course_manage','roster_manage','content_write','content_review','classroom_manage','assessment_write','mark','teaching_read','translate','translation_review','lecture_manage','path_manage','tutor_review'],Author:['content_write'],Reviewer:['content_review','translation_review'],TA:['classroom_manage','mark','teaching_read','lecture_manage'],Librarian:['library_manage'],Translator:['translate'],Seller:['course_manage'],Learner:[]};
test('every screen has a usable role-specific guide and only authorized navigation links',()=>{
 for(const [role,permissions] of Object.entries(caps)){
  const actor={role,roles:[role],permissions};
  for(const m of modules)for(const tab of tabsFor(actor,m.id,m.tabs)){
   const guide=getWorkflowGuide(actor,m.id,tab);
   assert.equal(guide.steps.length,3,role+' '+m.id+' '+tab);
   assert.ok(guide.goal.length>10);
   assert.ok(guide.steps.every(s=>s.length>20));
   for(const link of guide.links||[]){
    const dest=modules.find(m=>m.id===link.module);
    assert.ok(dest&&tabsFor(actor,dest.id,dest.tabs).includes(link.tab),role+' unauthorized '+link.tab);
   }
  }
 }
});
test('the learner guide explains submission, review and resubmission without staff authority',()=>{
 const actor={role:'Learner',permissions:[]};
 const submit=getWorkflowGuide(actor,165,'Assignments');
 assert.match(submit.steps.join(' '),/Write submission/);
 assert.match(submit.steps.join(' '),/Save/);
 assert.deepEqual(submit.links,[{module:166,tab:'Feedback',label:'Read returned feedback'}]);
 const denied=getWorkflowGuide(actor,166,'Marking queue');
 assert.match(denied.goal,/outside your current role/);
 assert.ok(!denied.links.some(x=>x.tab==='Marking queue'));
});
test('specialist home guides lead to their own authorized workspace',()=>{
 const targets={Librarian:'Resource management',Author:'Content editor',Reviewer:'Content review',TA:'Marking queue',Translator:'Translation queue / Editor',Seller:'Seller dashboard',Learner:'My courses'};
 for(const [role,tab] of Object.entries(targets)){
  const actor={role,permissions:caps[role]};
  assert.equal(getWorkflowGuide(actor,0,'').links[0].tab,tab);
 }
});
