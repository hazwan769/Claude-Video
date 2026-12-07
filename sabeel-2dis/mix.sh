#!/bin/bash
# usage: bash mix.sh [music file in assets/, default nasyid_raw.wav] [duck dB, default 14]
# Final audio: music + the waqf talk voice. All other clips are muted (Sabeel's old song removed).
# Edit times: talk 37.667-71.967 (source 0.00-34.30). Music ducked -14 dB under the voice, 0.6 s ramps.
set -e
cd "$(dirname "$0")/assets"
TS=37.667; TE=71.967; MUSIC=${1:-nasyid_raw.wav}; DB=${2:-14}
ffmpeg -v error -y -t 34.30 -i waqaf_talk.mp4 -vn -ac 1 -ar 48000 \
  -af "highpass=f=80,acompressor=threshold=-18dB:ratio=2:attack=10:release=150,loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=-24.0:measured_TP=-7.4:measured_LRA=3.9:measured_thresh=-34.2:offset=0.7:linear=true,afade=t=in:d=0.05,afade=t=out:st=34.0:d=0.3" \
  voice.wav
# duck envelope in dB: 0 outside, -14 inside [TS-0.3, TE-0.4], linear 0.6 s ramps
DUCK="-0.7-$DB*min(1,max(0,min((t-($TS-0.9))/0.6,(($TE-0.4)+0.6-t)/0.6)))"
ffmpeg -v error -y -i "$MUSIC" -i voice.wav -filter_complex \
  "[0]volume='pow(10,($DUCK)/20)':eval=frame[m];[1]adelay=${TS/./}|${TS/./},pan=stereo|c0=c0|c1=c0[v];[m][v]amix=inputs=2:normalize=0:duration=first,volume=1.6dB,alimiter=limit=0.89:level=false" \
  -ar 48000 -c:a pcm_s16le mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E " I:|Peak:"
