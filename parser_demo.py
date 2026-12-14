#定义Pydantic实体类
import json


class User(BaseModel):
    name:str=Field(description="用户姓名")
    age::int=Field(description="用户年龄")
    address:str=Field(description="用户地址")

if __name__=="__main__":
    #模拟大模型返回的json字符串
    json_text='{"name":"王飞龙“，”age":24,"address":"青年公寓“}'
    print("大模型响应的内容是：", json_text)
    parser=JsonOutputParser(pydantic_obiect=User)
    print(user)
    print("名字：",user.name)
    print("年龄：",user.age)
    user_dict = user.model_dump()
    print("转为字典：", user_dict)
    user_json = user.model_dump_json()
    print("转为json文本：", user_json)