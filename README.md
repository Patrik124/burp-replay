# burp-replay
This tool replays Burp-style HTTP requests from files.

Sample:

```
$ python3 main.py --base-url http://localhost:8000 -c 3
[0] 01-login.txt -> 501 357 bytes. 
[0] 02-profile.txt -> 200 4 bytes. 
[1] 01-login.txt -> 501 357 bytes. 
[1] 02-profile.txt -> 200 4 bytes. 
[2] 01-login.txt -> 501 357 bytes. 
[2] 02-profile.txt -> 200 4 bytes.
```
