import sys, subprocess
from PIL import Image
f, name = sys.argv[1], sys.argv[2]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
ts = [round(0.6 + (dur-1.0)*k/9, 2) for k in range(10)]
ims=[]
for i,t in enumerate(ts):
    p=f"frames/{name}_{i}.png"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(t),"-i",f,"-frames:v","1","-vf","scale=216:-1",p])
    ims.append(Image.open(p))
w,h=ims[0].size
out=Image.new('RGB',(w*5,h*2))
for i,im in enumerate(ims): out.paste(im,((i%5)*w,(i//5)*h))
out.save(f"frames/{name}_grid.png"); print(name, round(dur,1), ts)
