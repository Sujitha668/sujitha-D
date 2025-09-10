import hashlib

if __name__ == '__main__':
    n = int(input())
    integer_list = map(int, input().split())
    t = tuple(integer_list)
    
    # Convert tuple to string
    s = str(t)
    
    # Use hashlib to generate a stable hash
    h = hashlib.sha256(s.encode()).hexdigest()
    
    # Optionally, convert hex digest to int
    print(int(h, 16) % (10**18))  # Limiting size to match expected style
