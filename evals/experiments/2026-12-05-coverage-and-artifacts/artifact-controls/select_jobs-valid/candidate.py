def select_jobs(jobs,limit):
 if type(limit) is not int or limit<0: raise ValueError()
 if limit==0: return []
 result=[]
 for job in jobs:
  if job["enabled"] is True:
   result.append(job)
   if len(result)==limit: break
 return result
