import time
seconds=10
for i in range(1, seconds):
    print(i)
    seconds-=1
    time.sleep(1)
    if (seconds==0):
        print("fin")
        
