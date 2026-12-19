from datetime import datetime , timedelta

curr_time=datetime.now()

expire_time=curr_time + timedelta(minutes=30)

print(f" Expire Time {expire_time}")