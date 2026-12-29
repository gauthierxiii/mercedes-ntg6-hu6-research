// SPDX-License-Identifier: MIT
// Coordinates are continuous pixel edges. Right and bottom are exclusive.
(function(root) {
  'use strict';
  function layout(w,h,pw=1920,ph=720,mode='fit') {
    if (![w,h,pw,ph].every(n=>Number.isSafeInteger(n)&&n>0&&n<=32768))
      throw RangeError('Expected positive pixel dimensions up to 32768');
    if (!['fit','crop','stretch'].includes(mode)) throw RangeError('Unknown mode');
    const scale=(mode==='crop'?Math.max:Math.min)(pw/w,ph/h);
    const sx=mode==='stretch'?pw/w:scale, sy=mode==='stretch'?ph/h:scale;
    const width=w*sx,height=h*sy,x=(pw-width)/2,y=(ph-height)/2;
    const visible=Math.min(width,pw)*Math.min(height,ph);
    return Object.freeze({w,h,pw,ph,x,y,width,height,sx,sy,mode,
      native:w===pw&&h===ph,coverage:visible/(pw*ph),retained:visible/(width*height),
      touch(px,py) {
        if(!Number.isFinite(px)||!Number.isFinite(py)||px<0||py<0||px>=pw||py>=ph||
           px<x||py<y||px>=x+width||py>=y+height)return null;
        return {x:(px-x)/sx,y:(py-y)/sy};
      }});
  }
  // An authorized host supplies available modes, in its own order of preference.
  // Never claim a mode that the source has not offered.
  function select(modes,current,pw=1920,ph=720) {
    layout(pw,ph);
    if(!Array.isArray(modes))throw TypeError('Expected offered modes');
    const valid=modes.filter(m=>m&&Number.isInteger(m.width)&&Number.isInteger(m.height)
      &&m.width>0&&m.height>0&&m.width<=32768&&m.height<=32768);
    return valid.find(m=>m.width===pw&&m.height===ph)||
      valid.find(m=>current&&m.width===current.width&&m.height===current.height)||null;
  }
  function draw(canvas,source,mode='fit') {
    const transform=layout(source.videoWidth||source.naturalWidth||source.width,
      source.videoHeight||source.naturalHeight||source.height,canvas.width,canvas.height,mode);
    const {x,y,width,height}=transform, ctx=canvas.getContext('2d');
    ctx.save();ctx.resetTransform();ctx.fillStyle='#070a10';ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.drawImage(source,x,y,width,height);ctx.restore();
    return transform;
  }
  const api=Object.freeze({layout,select,draw});
  if(typeof module==='object')module.exports=api;else root.Projection=api;
})(globalThis);
