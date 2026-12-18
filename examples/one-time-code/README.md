# one-time-code

A login without a password: the person enters an email, gets a 6-digit code and enters it. This example shows the rules such a login needs.

- The code is random and has 6 digits.
- Only a hash of the code is stored, tied to the email.
- The code lives for 10 minutes.
- After 5 wrong attempts the code stops working.
- A code works once.
- A new code replaces the old one.

```bash
python3 otp.py
python3 -m unittest -q
```

`CodeStore` keeps everything in memory and takes the time as an argument, so the tests do not wait. It is a teaching example, not the code of app.uxhero.design: a real service also sends the email, limits how often a code can be requested and keeps its data in a database.
