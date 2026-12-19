# Animation seconds, end, center x/y on the 1920 x 1080 stage, opacity.
NAME='Fckn.g4b'
PLACES=[
(0,3,960,997,.94),
(5.6,8.5,1460,974,.72),
(12.35,15.48,525,800,.74),
(19,22.35,940,976,.74),
(26.05,29.6,1444,975,.73),
(31,34.5,420,465,.76),
(37.4,41.6,1000,978,.72),
(44.3,48.3,485,470,.73),
(50.65,53.6,1410,979,.74),
(54.25,57.72,960,1004,.92)]
def signature(t):
    for start,end,x,y,opacity in PLACES:
        if start<=t<end:
            f=min(1,(t-start)/.35,(end-t)/.42)
            return x,y,opacity*f*f*(3-2*f)
    return None
