id=$1
for u in "" ; do
for q in "hd_1080_1920" "hd_1920_1080" "hd_1080_2048" "hd_2048_1080" "uhd_1440_2560" "uhd_1440_2732" "uhd_2160_3840" "uhd_2160_4096" "uhd_2560_1440" "uhd_3840_2160"; do for f in 25 30 24 60 50; do
 url="https://videos.pexels.com/video-files/$id/$id-${q}_${f}fps.mp4"
 c=$(curl -s -o /dev/null -m 15 -r 0-10 -w '%{http_code}' $url)
 if [ "$c" = 206 -o "$c" = 200 ]; then curl -s -o $id.mp4 -m 200 $url; echo "$id $q $f $(stat -c %s $id.mp4)"; exit; fi
done; done; done; 
c=$(curl -sL -o $id.mp4 -m 200 -w '%{http_code} %{url_effective}' https://videos.pexels.com/video-files/$id/$id.mp4); echo "$id FALLO $c"
