A=(15117440 8947454 14388911 4065629 8814190 14388911 7646611); SS=(4 5 2 6 4.5 23 1); D=(3.6 3 3 3 3.6 5 3.4)
for i in 0 1 2 3 4 5 6; do
g="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
[ $i = 1 -o $i = 3 ] && g="scale=1120:-2,crop=1080:1920,fps=30,setsar=1"
[ $i = 0 ] && g="scale=1290:-2,crop=1080:1920:0:(ih-1920)/2,fps=30,setsar=1"
[ $i = 1 ] && g="$g,split[p][q];[q]crop=170:60:500:785,boxblur=12:3[r];[p][r]overlay=500:785"
[ $i = 4 ] && g="scale=1350:-2,crop=1080:1920:200:0,fps=30,setsar=1"
ffmpeg -v error -y -ss ${SS[$i]} -t ${D[$i]} -i clips/${A[$i]}.mp4 -loop 1 -t ${D[$i]} -r 30 -i o${i}a.png -loop 1 -t ${D[$i]} -r 30 -i o${i}b.png -filter_complex "[0:v]$g[v];[2:v]format=rgba,fade=in:st=0.9:d=0.3:alpha=1[b];[v][1:v]overlay=format=auto[x];[x][b]overlay=format=auto,format=yuv420p" -t ${D[$i]} -an -c:v libx264 -crf 17 -preset fast s$i.mp4; done
ffmpeg -v error -y -loop 1 -t 3.4 -r 30 -i fin.png -vf format=yuv420p -c:v libx264 -crf 17 s7.mp4
for i in 0 1 2 3 4 5 6 7; do echo "file s$i.mp4"; done > l.txt
T=$(python3 -c "print(3.6+3+3+3+3.6+5+3.4+3.4)")
ffmpeg -v error -y -f concat -i l.txt -i ../shorelit-media/audio/leberch-corporate-calm-603150.mp3 -af "atrim=0:$T,afade=in:d=0.3,afade=out:st=$(python3 -c "print($T-1)"):d=1,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:v libx264 -crf 22 -preset medium -c:a aac -b:a 192k -t $T -movflags +faststart -pix_fmt yuv420p piloto_video.mp4
