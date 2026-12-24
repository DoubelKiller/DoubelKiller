"""Illustrate the poster's 0–5 V control signal. No motor or hardware I/O."""
from pathlib import Path
from math import isclose

def sample(duty, count=1000):
    """Compare a normalised reference against an ideal symmetric triangle carrier."""
    if not (0 <= duty <= 1 and count > 0):
        raise ValueError("Duty must be in [0, 1] and sample count must be positive.")
    return [int(abs(2*(i+0.5)/count-1) < duty) for i in range(count)]

def average(duty):
    return 5.0*duty

def draw():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="360" viewBox="0 0 1000 360" role="img" aria-labelledby="name info">',
           '<title id="name">Control pulses around the neutral command</title>',
           '<desc id="info">Three ideal zero to five volt control waveforms. The midpoint is 50 percent duty. These are control signals, not measured motor voltages.</desc>',
           '<rect width="1000" height="360" rx="14" fill="#102a40"/>']
    def label(x,y,t,col='#edf6f9',size=22):
        svg.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-family="Arial, Helvetica, sans-serif">{t}</text>')
    for x,txt in ((28,'DUTY'),(174,'THREE PERIODS  /  LOGIC LEVEL 0–5 V'),(740,'MEAN'),(852,'COMMAND')):
        label(x,41,txt,'#83ecce',17)
    for i,rate in enumerate((30,50,70)):
        y=114+i*92
        label(28,y-8,f'{rate}%')
        label(740,y-8,f'{average(rate/100):.1f} V')
        label(852,y-8,['Side A','Neutral','Side B'][i])
        path=f'M174 {y}'
        for j in range(3):
            start=174+180*j
            left=start+90*(1-rate/100)
            right=start+90*(1+rate/100)
            path+=f' H{left:.1f} V{y-40} H{right:.1f} V{y} H{start+180}'
            svg.append(f'<path d="M{start} {y-50} v60" stroke="#487086" stroke-dasharray="4 4"/>')
        col=['#88c9ff','#71e6c6','#ffc267'][i]
        svg.append(f'<path d="{path}" stroke="{col}" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    label(28,337,'Ideal comparator model   /   Side labels indicate opposite directions. The motor has a separate supply.','#bdd5de',17)
    svg.append('</svg>')
    return '\n'.join(svg)+'\n'

if __name__ == "__main__":
    for p in range(101):
        bits = sample(p/100)
        assert sum(bits) == 10*p
        assert isclose(sum(bits)*5/len(bits), average(p/100), abs_tol=1e-12)
        assert isclose(average(p/100)+average(1-p/100),5)
    assert average(0.5)==2.5
    print('101 ideal duty settings passed. Neutral control level = 2.5 V.')
    Path(__file__).with_name('assets').joinpath('duty.svg').write_text(draw(), encoding='utf-8')
