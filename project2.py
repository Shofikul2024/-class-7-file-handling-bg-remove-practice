
'''
1. import korte hobe from PIL import image
2. import korte hobe from rembg import image
3.image ti ke input nite hobe
4.image ti ke  output nite hobe

.png   extension  thaka  image  er background  image remove  dile
easily  kaj kora jay
.

jode  .jpg diye image thake tobe background remove kora
onk difficult tokhon jpg ke  rgn te convert korte hoy


'''



from  PIL import Image
from rembg import remove
input_image ="sofi-input-image.png"
input_image_open=Image.open(input_image)
output_image=remove(input_image_open)
output_image.save("sofi-output-image.png")
print('process completed...')
