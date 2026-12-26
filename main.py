LINE = 'You typed for a minute, then vanished — I reheated tea twice for that cliffhanger.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
