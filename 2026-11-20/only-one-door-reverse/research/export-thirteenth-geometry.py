from pathlib import Path
import json
root=Path(__file__).parent
data=json.loads((root/'poki-live/third-thirteenth/stitched-geometry.json').read_text())
out={}
for key in ['fourth','fifth']:
    a=data[key]
    origin=a['offsets'][0][1] if key=='fifth' else 0
    out[key]={'bodies':[[x,y-origin,w,h] for x,y,w,h in a['bodies']],
        'teeth':[[x,y-origin,w,h] for x,y,w,h in a['teeth']],
        'minY':-origin,'height':a['height']-origin,
        'offsets':[[t,v-origin] for t,v in a['offsets']]}
target=root.parent.parent/'only-one-door-replica/outputs/js/part-three-thirteenth-geometry.js'
target.write_text('/* Visible guide silhouettes registered across scrolling frames. */\n'
    '(function(root){var geometry='+json.dumps(out,separators=(',',':'))+
    ';if(typeof module==="object"&&module.exports)module.exports=geometry;'
    'else root.partThreeThirteenthGeometry=geometry;})(globalThis);\n')
print(target)
