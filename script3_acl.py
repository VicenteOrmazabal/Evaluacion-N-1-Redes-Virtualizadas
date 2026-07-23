try:
    acl_num = int(input("Ingrese el número de ACL IPv4: "))

    if (1 <= acl_num <= 99) or (1300 <= acl_num <= 1999):
        print (f"El número {acl_num} corresponde a una ACL Estándar IPv4.")
    elif (100 <= acl_num <= 199) or (2000 <= acl_num <= 2699):
        print (f"El número {acl_num} corresponde a una ACL Extendida IPv4.")
    else:
        print (f"El número {acl_num} NO corresponde a una lista de acceso válida (Estándar o Extendida).")

except ValueError:
    print ("Error: Por favor, ingrese un valor numérico entero.")
