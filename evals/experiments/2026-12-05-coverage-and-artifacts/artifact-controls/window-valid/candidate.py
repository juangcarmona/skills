def window(events,start,end):
 if start>end: raise ValueError()
 return [p for t,p in events if start<=t<end]
