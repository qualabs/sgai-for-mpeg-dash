import sys, threading, urllib.request, subprocess, json
from pathlib import Path
sys.path.insert(0, "bin")
from conformance import behaviour, players
out = Path(sys.argv[1])
players.CONTENT_S = behaviour.CONTENT_S          # 60 s, as the battery serves it
fixture = """<?xml version="1.0"?>
<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" type="static" mediaPresentationDuration="PT5S" minBufferTime="PT2S">
  <BaseURL>https://ads-cdn.example.com/cr/ad1/</BaseURL>
  <Period id="ad1" duration="PT5S"><AdaptationSet contentType="video" mimeType="video/mp4">
    <SegmentTemplate timescale="1000" duration="2000" startNumber="1"
       initialization="$RepresentationID$/init.mp4" media="$RepresentationID$/$Number$.m4s"/>
    <Representation id="v720" bandwidth="1" width="1280" height="720"/></AdaptationSet></Period></MPD>"""
server = players._Server(players.Content(out / "content"))
(out / "content").mkdir()
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    origin = f"http://127.0.0.1:{server.server_address[1]}"
    m = behaviour.Media(server, origin).add(fixture, "https://ads-cdn.example.com/cr/ad1/ad1.mpd", 2.2)[0]
    k = players.cut_count(2.2)
    init = urllib.request.urlopen(m["local"] + "v720/init.mp4").read()
    print(f"declared SegmentTemplate@duration 2000/1000 = 2.0 s; real_segment_duration 2.2 s; content {players.CONTENT_S} s -> {k} whole segments, then it wraps")
    print("segment | first pts (s) | duration (s) = sum of packet durations | frames")
    for n in (1, 2, 3, 4, 5, k, k + 1):
        seg = urllib.request.urlopen(m["local"] + f"v720/{n}.m4s").read()
        f = out / f"seg{n}.mp4"
        f.write_bytes(init + seg)
        p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "packet=pts_time,duration_time", "-of", "json", str(f)], capture_output=True, text=True)
        pk = json.loads(p.stdout)["packets"]
        pts = min(float(x["pts_time"]) for x in pk)
        dur = sum(float(x["duration_time"]) for x in pk)
        print(f"{n} | {pts:.3f} | {dur:.3f} | {len(pk)}")
finally:
    server.shutdown(); server.server_close()
