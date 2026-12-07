# args errors exp
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

def add(*values , sign = 1):
    sum =0
    for b in values:
        sum = sum+b
    return sign*sum
print(add(1,2,3,4,5, sign = -1))
def error_log(first,*args):
    print(f'[{first}]', *args)

error_log('info','user login','wrong password')
error_log('error','not database found','check path')
