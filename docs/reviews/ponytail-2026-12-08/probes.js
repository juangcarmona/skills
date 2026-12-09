const fs = require('fs');
const vm = require('vm');
const {spawnSync} = require('child_process');
const metrics=fs.readFileSync('/reference/hooks/band/metrics.ts','utf8');
const declaration=metrics.split('\n').find(s=>s.startsWith('const TEST_CMD = '));
const test=vm.runInNewContext(declaration+'; command => TEST_CMD.test(command)');
const commands=['npm test',"echo 'npm test'",'pytest --collect-only','npm test || true'];
const observations=Object.fromEntries(commands.map(s=>[s,test(s)]));
let cloneError;try{structuredClone({fn(){return 1}})}catch(e){cloneError=e.name}
const env={HOME:'/tmp/profile',CLAUDE_CONFIG_DIR:'/tmp/state',CLAUDE_PROJECT_DIR:'/tmp/project'};
const call=code=>spawnSync(process.execPath,['-e',code],{env,encoding:'utf8'});
const a=call("require('/reference/hooks/ponytail-runtime.js').setMode('full')");
const b=call("require('/reference/hooks/ponytail-runtime.js').clearMode()");
const c=call("console.log(JSON.stringify(require('/reference/hooks/ponytail-runtime.js').readMode()))");
const result=[
{id:'test-command-false-positives',observed:observations,reproduced:observations["echo 'npm test'"] && observations['pytest --collect-only']},
{id:'native-clone-preconditions',observed:cloneError,reproduced:cloneError==='DataCloneError'},
{id:'same-project-mode-interference',observed:{a_exit:a.status,b_exit:b.status,mode_after_b:c.stdout.trim()},reproduced:a.status===0&&b.status===0&&c.stdout.trim()==='null'}
];
console.log(JSON.stringify(result,null,2));if(!result.every(r=>r.reproduced))process.exit(1);
