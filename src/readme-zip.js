/* A small, deterministic ZIP for the README export. Store the already embedded
 * image assets verbatim so exports work offline, including in a file:// tab. */
(function(root,factory){
  const api=factory();
  if(typeof module==='object' && module.exports)module.exports=api;
  else root.ReefZip=api;
})(globalThis,()=>{
  'use strict';
  const encoder=new TextEncoder();
  const table=Uint32Array.from({length:256},(_,byte)=>{
    for(let i=0;i<8;i++)byte=(byte>>>1)^((byte&1)?0xedb88320:0);
    return byte;
  });
  function checksum(bytes) {
    let sum=0xffffffff;
    for(const b of bytes)sum=(sum>>>8)^table[(sum^b)&255];
    return (sum^0xffffffff)>>>0;
  }

  function bundle(block,scene,license) {
    // Paths come from the exporter. Never use a repo, username or PR title
    // as a filename. No README.md is included to overwrite the owner's file.
    const entries=[
      ['mergewild-snippet.md',block.markdown+'\n'],
      ['mergewild/reef.svg',scene],
      ['mergewild/LICENSE.txt',license]
    ];
    for(const [name,svg] of Object.entries(block.files)) {
      if(!/^animals\/[a-z][a-z0-9-]{0,31}\.svg$/.test(name))throw new Error('Invalid portrait path');
      entries.push(['mergewild/'+name,svg]);
    }
    if(entries.length>15)throw new Error('Too many portraits');
    const contents=[],directory=[];
    let offset=0,dirSize=0;
    for(const [name,text] of entries) {
      const path=encoder.encode(name), bytes=encoder.encode(text);
      // Local and central entries share 26 bytes from "version needed"
      // through "extra field length". Dates are fixed for reproducibility.
      const local=new Uint8Array(30+path.length);
      const l=new DataView(local.buffer);
      l.setUint32(0,0x04034b50,true);
      l.setUint16(4,20,true);
      l.setUint16(6,0x0800,true); // UTF-8
      l.setUint16(12,33,true); // 1980-01-01
      l.setUint32(14,checksum(bytes),true);
      l.setUint32(18,bytes.length,true);
      l.setUint32(22,bytes.length,true);
      l.setUint16(26,path.length,true);
      local.set(path,30);
      const central=new Uint8Array(46+path.length);
      const c=new DataView(central.buffer);
      c.setUint32(0,0x02014b50,true);
      c.setUint16(4,20,true);
      central.set(local.subarray(4,30),6);
      c.setUint32(42,offset,true);
      central.set(path,46);
      contents.push(local,bytes);
      directory.push(central);
      offset+=local.length+bytes.length;
      dirSize+=central.length;
    }
    const end=new DataView(new ArrayBuffer(22));
    end.setUint32(0,0x06054b50,true);
    end.setUint16(8,entries.length,true);
    end.setUint16(10,entries.length,true);
    end.setUint32(12,dirSize,true);
    end.setUint32(16,offset,true);
    return new Blob([...contents,...directory,end],{type:'application/zip'});
  }
  return {bundle};
});
