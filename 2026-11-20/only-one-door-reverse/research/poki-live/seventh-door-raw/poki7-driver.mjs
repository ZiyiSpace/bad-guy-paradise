const disk = await import('node:fs/promises');
const setup = await disk.readFile('/tmp/poki-fast-canvas.mjs', 'utf8');
const batchCode = await disk.readFile('/tmp/poki-batch.mjs', 'utf8');
const moveCode = await disk.readFile('/tmp/poki7-move.inc', 'utf8');
const action = await disk.readFile('/tmp/poki7-action.mjs', 'utf8');
await eval('(async()=>{' + setup + batchCode + moveCode + 'try{' + action + `}finally{
await fs.writeFile('/tmp/poki7-observation-'+Date.now()+'.json', JSON.stringify(shotRecords,null,2));
}})()`);
