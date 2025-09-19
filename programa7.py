cantidad=int(input("ingresa cantidad:"))
precio=float(input("ingrese Precio:"))
total=cantidad*precio
if total >500:
    total*=0.8  #20% descuento
else: total*=0.9 #10% descuento
print("Tu total a pagar con descuento es",total)