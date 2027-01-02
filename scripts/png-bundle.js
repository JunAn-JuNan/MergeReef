'use strict';

// Base64 needs four bytes for every three in a UTF-8 page. Here each PNG
// byte stream is split into seven-bit groups. If a group would break the
// HTML or JS string, store it and the following group in ONE two-byte UTF-8
// character. No literal '<', NUL, line endings, double quotes or escapes.
function pack(bytes) {
  const special=[0,10,13,34,60,92];
  let text='', pending=-1, bits=0, count=0;
  function append(v) {
    if(pending!==-1) {
      text+=String.fromCharCode(128+pending*128+v);
      pending=-1;
    } else if((pending=special.indexOf(v))===-1) text+=String.fromCharCode(v);
  }
  for(const byte of bytes) {
    bits=(bits<<8)|byte;
    count+=8;
    while(count>=7) append(bits>>>(count-=7)&127);
  }
  if(count) append((bits<<(7-count))&127);
  // A final unpaired special uses its own range.
  if(pending!==-1) text+=String.fromCharCode(1024+pending);
  return text;
}

// Inlined once in the offline page. Keep the existing PNG data URLs for
// Canvas, exported SVG and contributor cards, including the original bytes.
function unpack(text) {
  const special=[0,10,13,34,60,92];
  let bytes='', bits=0, count=0;
  function append(v) {
    bits=(bits<<7)|v;
    count+=7;
    if(count>=8) bytes+=String.fromCharCode(bits>>>(count-=8)&255);
  }
  for(let i=0;i<text.length;i++) {
    const c=text.charCodeAt(i);
    if(c>=1024) append(special[c-1024]);
    else {
      if(c>=128) append(special[(c>>7)-1]);
      append(c&127);
    }
  }
  return 'data:image/png;base64,'+btoa(bytes);
}

function bundle({scenes,atlases,naps,...data}) {
  const json=value=>JSON.stringify(value).replaceAll('<','\\u003c');
  const map=(values,encode)=>'{'+Object.entries(values).map(([key,value])=>
    json(key)+':'+encode(value)).join(',')+'}';
  const images=values=>map(values,url=>'unpack("'+pack(Buffer.from(url.split(',')[1],'base64'))+'")');
  return 'window.ReefAssets=(()=>{'+unpack+'\nreturn Object.assign('+json(data)+
    ',{scenes:'+map(scenes,images)+',atlases:'+images(atlases)+',naps:'+images(naps)+'});})();';
}

module.exports={bundle,pack,unpack};
