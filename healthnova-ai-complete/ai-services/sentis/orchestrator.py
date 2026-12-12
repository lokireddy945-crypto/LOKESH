MODULES={}
def register(name,handler):
 if name in MODULES:raise ValueError('Module already registered')
 MODULES[name]=handler
def dispatch(name,**kwargs):
 if name not in MODULES:return {'status':'not_configured','module':name,'result':None}
 return MODULES[name](**kwargs)
