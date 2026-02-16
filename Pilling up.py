T = int(input())

for _ in range(T):
    n = int(input())
    blocks = list(map(int, input().split()))
    
    last = float('inf')
    
    while blocks:
        if blocks[0] >= blocks[-1]:
            pick = blocks.pop(0)
        else:
            pick = blocks.pop()
        
        if pick <= last:
            last = pick
        else:
            print("No")
            break
    else:
        print("Yes")
