# Definindo os valores conforme o enunciado
p = True
q = True
r = False

# a) p + q  (p OU q)
a = p or q
print("a) p + q =", a)

# b) p + r  (p OU r)
b = p or r
print("b) p + r =", b)

# c) q . r  (q E r)
c = q and r
print("c) q . r =", c)

# d) (q . r)'  NÃO (q E r)
d = not (q and r)
print("d) (q.r)' =", d)

# e) q + r  (q OU r)
e = q or r
print("e) q + r =", e)

# f) p'  (NÃO p)
f = not p
print("f) p' =", f)

# g) (p . r)'  NÃO (p E r)
g = not (p and r)
print("g) (p.r)' =", g)