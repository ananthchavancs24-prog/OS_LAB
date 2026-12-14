cap = int(input("Enter bucket capacity: "))
rate = int(input("Enter output rate: "))
n = int(input("Enter number of time intervals: "))
bucket = dropped_total = sent_total = t = 0
print("Time | Incoming | Accepted | Dropped | Transmitted | Remaining")
while t < n or bucket > 0:
    t += 1
    incoming = int(input(f"Enter packets arriving at time {t}: ")) if t <= n else 0
    accepted = min(incoming, cap - bucket)   # fit what fits
    bucket += accepted
    sent = min(bucket, rate)                 # leak the lesser
    bucket -= sent
    dropped_total += incoming - accepted
    sent_total += sent
    print(t, incoming, accepted, incoming - accepted, sent, bucket, sep=" | ")
print("Total packets transmitted:", sent_total)
print("Total packets dropped:", dropped_total)
