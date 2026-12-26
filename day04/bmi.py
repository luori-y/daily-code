height = float(input("请输入身高(m)：")) # 输入身高并转换类型方便参与后面计算
weight = float(input("请输入体重(kg)：")) # 输入体重并转换类型方便参与后面计算
BMI = weight/(height*height) # BMI计算公式
# print("BMI指数为：",+BMI) # 输出BMI指数并验证结果
# 使用format()方法格式化输出用户各项信息，.2f表示保留两位小数
print("身高为：{0}m\t体重为：{1}kg\tBMI为：{2:,.2f}".format(height,weight,BMI))

