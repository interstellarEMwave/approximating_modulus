import numpy as np
import matplotlib.pyplot as plt


def generate_sequence(n, number_of_data_points):
    return np.mod(np.arange(0, number_of_data_points), n)


def make_coeffs(n):
    real = [(0, (n-1)/2)]
    for i in range(n//2): 
        real.append(((i+1)/n, -0.5))  
    
    imag = []
    for i in range((n-1)//2):
        imag.append(((i+1)/n, 1/(2*np.tan((i+1)*np.pi/n))))

    
    return real, imag



def make_analytic_spectrum(real, imag, N):
    spec_real = np.zeros(N//2 + 1)
    spec_imag = np.zeros(N//2 + 1)
        
    
    for i in range(len(real)):
        t = int(np.round(real[i][0] * N))
        spec_real[t] = real[i][1]
    
    for i in range(len(imag)):
        t = int(np.round(imag[i][0] * N))
        spec_imag[t] = imag[i][1]
    
    return spec_real, spec_imag



def make_analytic_sequence(x, real, imag, n, N):

    out = np.ones(N)*real[0][1]
    
    for i in range(1, len(real)):
        out += 2*real[i][1] * np.cos(2*np.pi * x * real[i][0])
    for i in range(len(imag)):
        out += -2*imag[i][1] * np.sin(2*np.pi * x * imag[i][0])
    

    return out



def approx_modulus():
    while(True):
        n = int(input("n:\n"))
        if(n == -1):
            break
        
        N = 100 * n
        
        
        an_c_real, an_c_imag = make_coeffs(n)
        print(an_c_real)
        print(an_c_imag)
        an_spec_real, an_spec_imag = make_analytic_spectrum(an_c_real, an_c_imag, N)

        
        upsampling_rate = 100
        
        w = np.fft.rfftfreq(N)
        x1 = np.arange(0, N)
        x2 = np.arange(0, upsampling_rate*N)/upsampling_rate
        
        analytic_sequence = make_analytic_sequence(x1, an_c_real, an_c_imag, n, N)
        upsampled_analytic_sequence = make_analytic_sequence(x2, an_c_real, an_c_imag, n, upsampling_rate*N) 
        print(np.max(upsampled_analytic_sequence[:2*N])/np.max(analytic_sequence))

        fig, ax = plt.subplots(3)
        ax[0].plot(w, an_spec_real)
        ax[1].plot(w, an_spec_imag)
        ax[2].plot(analytic_sequence[:3*n])
        ax[2].plot(x2[:upsampling_rate*3*n], upsampled_analytic_sequence[:upsampling_rate*3*n])
        plt.show()



approx_modulus()
