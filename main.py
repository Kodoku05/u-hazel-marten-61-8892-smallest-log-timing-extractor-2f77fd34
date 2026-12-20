import glob,re;print(sum(map(int,re.findall(r'took=(\d+)ms',open(f:=glob.glob('/input/*')[0]).read()))),file=open(f.replace('in','out'),'w'))
