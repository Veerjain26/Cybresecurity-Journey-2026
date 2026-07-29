print("-"*80)
print("       WELCOME   TO  IN    QUADRATIC    EQUATION   CALCULATOR    ")
print("-"*80)
a = float(input("write coeffecient of x^2= "))
b = float(input("write coeffeciect of x = "))
c = float(input("constant term = "))
discriminant = b**2 - 4*a*c
root1 = ((-b + (discriminant)**0.5)/(2*a))
root2 = ((-b - (discriminant)**0.5)/(2*a))
print(" ")
print("Your equation is =" , a,"x^2 +", b,"x + ",c ,"= 0")
print(" ")
if discriminant > 0:
  print("The equation has two real roots.")
elif discriminant == 0:
  print("The equation has two real and equal root.")
else:
  print("The equation has no real roots.")
print("Sum of the roors = " , -b/a)
print("Product of roots = " , c/a)
print("first root of the equation" , root1)
print("second root of the equation" , root2)
