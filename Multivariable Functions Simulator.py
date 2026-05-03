print("EQUATION: ")
print("line")
print("circle")
print("ellipse")
print("parabola")
print("hyperbola")
print("plane")
print("ellipsoid")
print("paraboloid")
print("one sheet hyperboloid")
print("two sheet hyperboloid")
print("cone")
print("cylinder")
print("sphere")
a = input("enter the name of equation: ")
if a=='line':
    print("y=m*x+c")
    import numpy as np
    import matplotlib.pyplot as plt
    x=np.linspace(-100,100,500)
    m=int(input("enter slope: "))
    c=int(input("enter y intercept: "))
    y=m*x+c
    plt.plot(x,y)
    plt.show()
if a=='circle':
    print("(y-b)^2+(x-a)^2=r^2")
    import numpy as np
    import matplotlib.pyplot as plt
    r=int(input("enter radius: "))
    a=int(input("enter x intercept: "))
    b=int(input("enter y intercept: "))
    x=np.linspace(a-r,r+a,400)
    y1=np.sqrt(r**2- (x-a)**2)+b
    y2=-np.sqrt(r**2-(x-a)**2)+b
    plt.plot(x,y1,color='blue')
    plt.plot(x,y2,color='blue')
    plt.xlabel('x axis')
    plt.ylabel('y axis')
    plt.gca().set_aspect('equal')
    plt.show()
if a=='parabola':
    print("y=ax^2+hx+k")
    import numpy as np
    import matplotlib.pyplot as plt
    x=np.linspace(-100,100,500)
    a=int(input("enter a: "))
    h=int(input("enter h: "))
    k=int(input("enter k: "))
    y=a*x**2+h*x+k
    plt.plot(x,y)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
if a=='ellipse':
    print("(x-x1)^2/a^2 + (y-y1)^2/b^2 = 1")
    import numpy as np
    import matplotlib.pyplot as plt
    a=int(input("enter a: "))
    b=int(input("enter b: "))
    x1=int(input("enter x1: "))
    y11=int(input("enter y1: "))
    x=np.linspace(-a+x1,a+x1,400)
    inside=1-((x-x1)/a)**2
    inside[inside<0]=np.nan
    y1=np.sqrt(inside)*b+y11
    y2=-np.sqrt(inside)*b+y11
    plt.plot(x,y1,color='blue')
    plt.plot(x,y2,color='blue')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.gca().set_aspect('equal')
    plt.show()
if a=='ellipsoid':
    print("x=x1+asin(theeta).cos(phi)")
    print("y=y1+bsin(theeta).sin(phi)")
    print("z1+c.cos(theeta)")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection = '3d')
    theeta=np.linspace(0,np.pi,500)
    phi=np.linspace(0,2*np.pi,500)
    a=int(input("enter a: "))
    b=int(input("enter b: "))
    c=int(input("enter c: "))
    x1=int(input("enter x1: "))
    y1=int(input("enter y1: "))
    z1=int(input("enter z1: "))
    theeta,phi=np.meshgrid(theeta,phi)
    x=x1+a*np.sin(theeta)*np.cos(phi)
    y=y1+b*np.sin(theeta)*np.sin(phi)
    z=z1+c*np.cos(theeta)
    plt.plot(x,y,z,color='blue')
    plt.show()
if a=='sphere':
    print("x=x1+r.sin(a).cos(b)")
    print("y=y1+r.sin(a).sin(b)")
    print("z=z1+r.cos(a)")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection='3d')
    r=int(input("enter r: "))
    a=np.linspace(0,np.pi,500)
    b=np.linspace(0,2*np.pi,500)
    a,b=np.meshgrid(a,b)
    x1=int(input("enter x1: "))
    y1=int(input("enter y1: "))
    z1=int(input("enter z1: "))
    x=r*np.cos(b)*np.sin(a)+x1
    y=r*np.sin(a)*np.sin(b)+y1
    z=r*np.cos(a)+z1
    plt.plot(x,y,z)
    plt.show()
if a=='cylinder':
    print("x=r.cos(a)")
    print("y=r.sin(b)")
    print("z=free variable")
    import numpy as np 
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection = '3d')
    a=np.linspace(0,2*np.pi,500)
    r=int(input("enter height:"))
    z=np.linspace(0,r,500)
    x=r*np.cos(a)
    y=r*np.sin(a)
    a,z=np.meshgrid(a,z)
    plt.plot(x,y,z,color=input("enter color: "))
    plt.show()
if a=='2 sheet hyperboloid':
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection='3d')
    a=int(input("enter a: "))
    b=int(input("enter b: "))
    c=int(input("enter c: "))
    x1=int(input("enter x1: "))
    y11=int(input("enter y1: "))
    x=np.linspace(-20,20,600)
    y=np.linspace(-20,20,600)
    x,y=np.meshgrid(x,y)
    inside=1+((x-x1)/a)**2+((y-y11)/b)**2
    inside[inside<0]=np.nan
    z1=np.sqrt(inside)*c
    z2=-np.sqrt(inside)*c
    plt.plot(x,y,z1)
    plt.plot(x,y,z2)
    plt.show()
if a=='1 sheet hyperboloid':
    print("x=r.sin(a).cos(b)")
    print("y=r.sin(a).sin(b)")
    print("z=r.sin(a)")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d 
    ax=plt.axes(projection='3d')
    r=int(input("enter r: "))
    a=np.linspace(0,2*np.pi,500)
    b=np.linspace(0,2*np.pi,500)
    a,b=np.meshgrid(a,b)
    x=r*np.sin(a)*np.cos(b)
    y=r*np.sin(a)*np.sin(b)
    z=r*np.sin(a)
    plt.plot(x,y,z,color='blue')
    plt.show()
if a=='hyperbola':
    print("x^2/a - y^2/b =1")
    import numpy as np
    import matplotlib.pyplot as plt
    x1=int(input("enter x1: "))
    y11=int(input("enter y1: "))
    a1=int(input("enter a: "))
    b1=int(input("enter b: "))
    x=np.linspace(-7,7,400)
    include=1+((x-x1)/a1)**2
    include[include<0]=np.nan
    y1=np.sqrt(include)*b1+y11
    y2=-np.sqrt(include)*b1+y11
    plt.plot(x,y1,color='blue')
    plt.plot(x,y2,color='blue')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
if a=='cone':
    print("x=x1+r1.cos(theeta)")
    print("y=y1+r1.sin(theeta)")
    print("z=z1+k.r1")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection='3d')
    theeta=np.linspace(0,2*np.pi,500)
    r=int(input('enter r: '))
    r1=np.linspace(0,r,100)
    k=int(input('enter slope: '))
    theeta,r1=np.meshgrid(theeta,r1)
    x1=int(input('enter x1: '))
    y1=int(input('enter y2: '))
    z1=int(input('enter z1: '))
    x=x1+r1*np.cos(theeta)
    y=y1+r1*np.sin(theeta)
    z=z1+k*r1
    ax.plot_surface(x,y,z)
    plt.show()
if a=='paraboloid':
    print("x=x1+(r/a)^2.cos(theeta)")
    print("y=y1+(r/a)^2.cos(theeta)")
    print("z=z1+r")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection='3d')
    theeta=np.linspace(0,2*np.pi,500)
    r=int(input("enter r: "))
    r1=np.linspace(0,r,500)
    theeta,r1=np.meshgrid(theeta,r1)
    x1=int(input('enter x1: '))
    y1=int(input('enter y2: '))
    z1=int(input('enter z1: '))
    a1=int(input('enter a: '))
    b=int(input('enter b: '))
    x=x1+np.sqrt(r1/a1)*np.cos(theeta)
    y=y1+np.sqrt(r1/b)*np.sin(theeta)
    z=z1+r1
    plt.plot(x,y,z)
    plt.show()
if a=='plane':
    print("A(x-x1)+B(y-y1)+C(z-z1)=0")
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits import mplot3d
    ax=plt.axes(projection='3d')
    A=int(input("enter A: "))
    B=int(input("enter B: "))
    C=int(input("enter C: "))
    x1=int(input("enter x1: "))
    y1=int(input("enter y1: ")) 
    z1=int(input("enter z1: "))
    x=np.linspace(-100,100,500)
    y=np.linspace(-100,100,500)
    x,y=np.meshgrid(x,y)
    z=(-A*(x-x1)-B*(y-y1))/C+z1
    plt.plot(x,y,z)
    plt.show()

