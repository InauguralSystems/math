from pathlib import Path
import re
lst=['conformal-barrier','controls','radial-criterion','rank-extension','lens-proof','spiral-extension','analytic-tie']
titles=['A diagonal barrier from the inside or outside','Exact checks on the sharp tip and the triangle','What an interior reference point can detect','A moving family with singular configurations','When a radius separates two spiral arms','What happens at the critical spiral slope','When two spiral arms reach their limits together']
s=Path('ui.head').read_text()
s=s.replace('Follow a square from a circle to a rough boundary. If its two diagonals keep enough separation along the curve, it cannot shrink to a point.', 'Track a group of squares while deforming a circle into a rough boundary. A lower bound on the gap between opposite vertices prevents collapse.')
for i,(f,t) in enumerate(zip(lst,titles),1):
    part=Path(f+'.part').read_text()
    part=re.sub(r'<h1[^>]*>.*?</h1>','',part)
    part=re.sub(' id="[^"]+"','',part)
    part=part.replace('<p><math display="block"', '<p class="math"><math display="block"').replace('<table>', '<div class="scroll"><table>').replace('</table>','</table></div>')
    assert part.count('<table>')==part.count('</table>')
    s+=f'<details id="section-{i}"><summary><b>0{i}</b>{t}</summary><article>'+part+'</article></details>\n'
s+=Path('ui.tail').read_text().replace('.1+.38*f','.1+.33*f')
Path('Square_Peg_Diagonals.html').write_text(s)
