from sqlalchemy import create_engine , text,Column,Integer,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker

h=None
l=None

engine=create_engine('sqlite:///dollar.db')

Session=sessionmaker(bind=engine)

sessionlocal=Session()

sessionlocal.execute((text('SELECT 1')))

Base=declarative_base()

class User(Base):
    __tablename__='users'
    id = Column(Integer,primary_key=True)
    user_id=Column(String)#unique
    rate=Column(Float)
    hl=Column(String)

Base.metadata.create_all(engine)


def add_h(user_id,rate,high='high'):
    user=User(user_id=user_id,rate=rate,hl=high)
    sessionlocal.add(user)
    sessionlocal.commit()
    return 1


def add_l(user_id,rate,high='low'):
    user=User(user_id=user_id,rate=rate,hl=high)
    sessionlocal.add(user)
    sessionlocal.commit()
    return 1


def delete(cid,rate,hl):
    that=sessionlocal.query(User).filter(User.user_id==cid,User.rate==rate,User.hl==hl).first()
    sessionlocal.delete(that)
    sessionlocal.commit()


def check(r):
    global l
    global h
    # for i in all:
    #     if i.hl=='high':
    #         hs=sessionlocal.query(User).filter((i.rate)<r).all()
    #         print('a')
    #     elif i.hl=='low':
    #         hl=sessionlocal.query(User).filter((i.rate)>r).all()

    hs=sessionlocal.query(User).filter((User.rate)<r,User.hl=='high').all()
    hl=sessionlocal.query(User).filter(User.rate>r , User.hl=='low').all()
    return hs+hl

if __name__ == '__main__':
    for i in check(169000):
        print(i.user_id)