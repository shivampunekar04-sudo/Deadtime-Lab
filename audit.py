from pathlib import Path
import subprocess
from overlap import clearances
from timing import both_directions

HIGH=(12,65)
LOW=(20,40)

def audit(exe):
    for tick in (5,10,20,25,50):
        required=both_directions(tick,HIGH,LOW,10)
        for gap in (required-1,required,required+1):
            commands=('2'*32+'1'*32)*4
            out=subprocess.check_output([str(Path(exe).resolve()),str(gap)],
                                        input=commands,text=True).strip()
            margins=list(clearances(out,tick,HIGH,LOW))
            yield tick,gap,len(margins),min(margins),min(margins)>=10

if __name__=='__main__':
    import sys,csv
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['tick_ns','gap_ticks','edges','min_clearance_ns','meets_reserve'])
    writer.writerows(audit(sys.argv[1]))
