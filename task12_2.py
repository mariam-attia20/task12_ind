#libraries
import numpy as np
import matplotlib.pyplot as plt

#build rotation matrices
def rotation_matrix_x(theta):
    c ,s = np.cos(theta), np.sin(theta)
    return np.array([[1,0,0] , [0, c, -s] , [0 ,s ,c]])

def rotation_matrix_y(theta):
    c ,s = np.cos(theta) , np.sin(theta)
    return np.array([[c, 0, s] , [0 ,1, 0] , [-s ,0, c]])
def rotation_matrix_z(theta):
    c ,s = np.cos(theta) ,np.sin(theta)
    return np.array([[c,-s, 0] , [s, c, 0] , [0, 0 ,1]])
#homogeneous transformation matrix(HTM)
def build_htm(tx , ty, tz, rx, ry, rz):
    #rotation (RZ * RY * RX)
    R = rotation_matrix_x(rx) @ rotation_matrix_y(ry) @ rotation_matrix_z(rz)
    #HTM
    HTM = np.eye(4)
    HTM[:3, :3] = R
    HTM[:3, 3] = [tx , ty , tz]
    return HTM
#apply transformation
def transform_point(points , HTM):
    #convert to homogeneous coords
    homogeneous = np.hstack((points , np.ones((points.shape[0], 1))))
    transformed = (HTM @ homogeneous.T ).T
    return transformed[:, :3]


if __name__ == "__main__":
    #input points cloud
    points = np.array([[0,0,0], [1,0,0] ,[0,1,0],[0,0,1], [1,1,1]])
    #translation and rotation
    tx, ty, tz = 1, 2, 0.5 #move
    rx , ry , rz = 0, 0, np.pi/4 #rotates 45° araund z-axis
    #build HTM
    HTM = build_htm( tx, ty, tz ,rx , ry , rz)
    #transform
    transformed_points = transform_point(points , HTM)
     #plot 
    fig = plt.figure()
    ax = fig.add_subplot(111 , projection= '3d')
    ax.scatter(points[:,0] ,points[:, 1] , points[:,2] , c="b" , label= "original")

    ax.scatter(points[:,0] , transformed_points[:,1] , transformed_points[:,2], c='r', label= "transformed")
    ax.legend()
    ax.set_xlabel('X')
    ax.set_ylabel('y')
    ax.set_zlabel('Z')
    plt.show()
