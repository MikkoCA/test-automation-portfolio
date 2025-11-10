from faker import Faker

f = Faker()

def fake_email(): return f.unique.email()

def fake_name():  return f.name()

