namespace = {}
namespace_no_builtins = namespace.copy()
namespace_no_builtins['__builtins__'] = None
while (c:=input()):
    A = 10
    try:
        if c[0] == '#':
            continue
        l = c.split("=", 1)
        match len(l):
            case 1:
                res = eval(c, namespace_no_builtins, namespace_no_builtins)
                print(res)
            case 2:
                iden = l[0].split(" ")[0]
                if not iden.isidentifier():
                    raise AssertionError
                res = eval(l[1], namespace_no_builtins, namespace_no_builtins)
                namespace_no_builtins[iden] = res 
    except AssertionError:
        print('Assignment error')
    except TypeError as e:
        if "'NoneType' object is not subscriptable" in str(e):
            print("Name error")
        else:
            print("Runtime error")
    except SyntaxError:
        print("Syntax error")
    except Exception:
        print('Runtime error')