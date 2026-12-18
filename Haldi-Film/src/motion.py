import subprocess,sys,numpy as np
w,h=270,480;d=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w).astype(float)
e=np.abs(np.diff(d,axis=0)).mean((1,2));print('frames',len(d));print(' '.join(f'{x:.1f}' for x in e[::5]))
j=[(i+1,round(e[i],1),round(e[i]/max(.3,(e[i-1]+e[i+1])/2),2)) for i in range(1,len(e)-1) if e[i]>1.6*(e[i-1]+e[i+1])/2];print('spikes',j,'min',e.min())
