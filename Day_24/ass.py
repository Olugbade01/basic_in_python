
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


nums = np.array([[0, 1, 2, 3],
        [4,5,6,7],
        [8,9,10,11]])

# print(type(nums))

# print(nums.shape)
# print(nums.size)

# add_10 = nums + 10
sub_10 = nums - 10
mult_10 = nums * 10

div_10 = nums / 10
modul_2 = nums % 2
floor_div_2 = nums // 2

power_3 = nums ** 3
float_nums = nums / 2.1
# print(float_nums.dtype)
# print(type(float_nums))


# conveting from one data type to another 

# number = np.array([0, -1, 6,8, False, True], dtype='bool')
str_nums = np.array([2,3,4,5,6,7,8, True, False]).astype('str')
dats = np.array([True, False, True, False]).astype('str')

# # print(dats)
# print(str_nums[::])
# # print(nums[::-1])
# print(nums[::-1, ::-1])
# print(nums[1,2])
# # print(str_nums)

# Randoms from numpy 

random_float = np.random.random(5)
# print(random_float)

randint_numpy = np.random.randint(2,9, size=6)
two_dimen_ranndint = np.random.randint(0, 50, size=(5,10))
# print(two_dimen_ranndint)

# normal_array = np.random.normal(70, 15, 50)

# # print(normal_array)

# sns.set_theme(style='whitegrid', palette='deep', font_scale=1.2)

# plt.hist(normal_array, color="blue", bins=50)

# plt.savefig('plotted_graph.png')

# Matrix in Numpy

# a_3_by_3 = np.matrix(np.random.randint(1,20, (3,3)))

# print(a_3_by_3)

# whole_numbs = np.arange(2,20,2)

# print(whole_numbs)

line_space = np.linspace(4, 10, num=10)

# print(line_space)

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
# # plt.show()

# plt.savefig('res.png')

# Gaussian distribution
# mu = 28
# sigma = 15
# samples = 100000

# x = np.random.normal(mu, sigma, samples)
# ax = sns.distplot(x);
# ax.set(xlabel="x", ylabel='y')
# plt.show()

