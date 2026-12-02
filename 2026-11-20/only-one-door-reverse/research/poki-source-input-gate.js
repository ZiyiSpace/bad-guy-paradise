// Scope input to this agent-owned source page. No game state is inspected.
(()=>{
  if(window.__pokiSourceInputGate){window.__pokiSourceInputGate.log=[];return;}
  const types=['keydown','keyup','mousedown','mouseup','click','pointerdown','pointerup'];
  const gate={log:[],allow:null};
  const filter=e=>{
    if(!e.isTrusted)return;
    const own=gate.allow&&gate.allow.code===e.code&&gate.allow.type===e.type;
    gate.log.push({type:e.type,code:e.code||null,at:performance.now(),accepted:!!own});
    if(own){gate.allow=null;return;}
    e.preventDefault();e.stopImmediatePropagation();
  };
  for(const type of types)window.addEventListener(type,filter,true);
  gate.restore=()=>{
    for(const type of types)window.removeEventListener(type,filter,true);
    delete window.__pokiSourceInputGate;
  };
  window.__pokiSourceInputGate=gate;
})();
