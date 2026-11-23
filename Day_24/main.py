import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# print("numpy:", np.__version__)
# print(dir(np))

# list_numbs = [4,5,6,7,8]

# array_num = np.array(list_numbs, dtype=float)

# # print(type(array_num))
# # print(array_num)
# two_dimensional_list = [[0,1,2], [3,4,5], [6,7,8]]

# two_dim = np.array(two_dimensional_list)


# print(two_dim)
# print('Shape:', two_dim.shape)

# x = np.logspace(10, 100, num=4)

# print(x)
# np_normal_dis = np.random.normal(5, 0.5, 100)

# print(np_normal_dis)
# print(np_normal_dis.mean())
# print(np_normal_dis.std())
# print(np_normal_dis.min())
# print(np_normal_dis.max())
# np_normal_dis = np.random.normal(5, 0.5, 100)
# sns.set()

# plt.hist(np_normal_dis, color='yellow', bins=20)
# plt.xlabel('Value')
# plt.ylabel('Frequency')
# plt.title('Normal Distribution')
# plt.show()

# Dot Product 


# f = np.array([1,2,3])
# g = np.array([4,5,3])

# dot_product = np.dot(f, g)
# print(dot_product)
h = [[1,2],[3,4]]
i = [[5,6],[7,8]]

# matrix_mul = np.matmul(h, i)
# det_ = np.linalg.det(i)
# print(matrix_mul)
# print(det_)

# temp = np.array([5,10,15,20,25])
# pressure = temp * 2 + 5

# plt.plot(temp, pressure)

# plt.xlabel('Temperature in oC')
# plt.ylabel('Pressure in atm')   
# plt.title('Temperature vs Pressure')
# plt.show()

# Gaussian distribution
mu = 28
sigma = 15
samples = 100000

x = np.random.normal(mu, sigma, samples)
ax = sns.distplot(x);
ax.set(xlabel="x", ylabel='y')
plt.show()