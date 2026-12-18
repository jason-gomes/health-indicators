import katex from 'katex';
import fs from 'node:fs';
const list = JSON.parse(fs.readFileSync(0,'utf8'));
const out = list.map(t => {
  let h = katex.renderToString(t, {output:'mathml', displayMode:true, throwOnError:true, strict:'ignore'});
  h = h.replace(/<annotation[^>]*>[\s\S]*?<\/annotation>/g,'').replace(/<span class="katex-mathml">|<\/span>/g,'').replace(/<span class="katex-display">|<span class="katex">/g,'');
  return h;
});
process.stdout.write(JSON.stringify(out));
