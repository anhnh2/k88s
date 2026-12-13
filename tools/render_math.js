/* Build-time TeX → SVG: the published website does not require MathJax or a CDN. */
const fs=require('fs');
const path=require('path');
let base;
try { base=path.dirname(require.resolve('mathjax-full/package.json'))+'/js'; }
catch(e) { base='/opt/nvm/versions/node/v22.16.0/lib/node_modules/mathjax-full/js'; }
const {mathjax}=require(base+'/mathjax.js');
const {TeX}=require(base+'/input/tex.js');
const {SVG}=require(base+'/output/svg.js');
const {liteAdaptor}=require(base+'/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require(base+'/handlers/html.js');
const {AllPackages}=require(base+'/input/tex/AllPackages.js');
const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);
const html=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
const entries=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
let errors=[];
for (const e of entries){
 try{
  const container=html.convert(e.tex,{display:e.display});
  let outer=adaptor.outerHTML(container);
  if(outer.includes('data-mml-node="merror"')){errors.push({tex:e.tex,error:'merror'});continue;}
  const svgStart=outer.indexOf('<svg');
  const svgEnd=outer.lastIndexOf('</svg>');
  const svg=svgStart>=0 && svgEnd>svgStart ? outer.slice(svgStart,svgEnd+6) : null;
  if(!svg)throw Error('No svg');
  const fixed=svg.replace(/width="([\d.]+)ex"/,(_,x)=>`width="${(Number(x)*8).toFixed(2)}"`).replace(/height="([\d.]+)ex"/,(_,x)=>`height="${(Number(x)*8).toFixed(2)}"`);
  fs.mkdirSync(path.dirname(e.path),{recursive:true}); fs.writeFileSync(e.path,fixed);
 }catch(ex){errors.push({tex:e.tex,error:String(ex)});}
}
console.log('Math formula results: '+(entries.length-errors.length)+'/'+entries.length);
if(errors.length){console.error(errors);process.exit(2);}
