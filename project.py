# image import korar step


'''
ai 3 ta pypi  packasge  manager  theke   pc te jekhane project korbo
oikhane terminal a install korte hobe

pip install pillow
pip install rembg
pip install onnxruntime



'''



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



'''   
 # aita  rabbil vaiya ar  code 
from  PIL import Image
from rembg import remove
input_image ="shofikul-presentation-input.jpg"
input_image_open=Image.open(input_image)
output_image=remove(input_image_open)
output_image.save("shofikul-output-image.jpg")
print('process completed...')

'''






#  aita rabbil vaiYA AR CODE AR motoi  but chatgtp theke kicu correction kora hoyece


'''


from PIL import Image
from rembg import remove

# Input image path
input_image = "shofikul-presentation-input.jpg"

# Open the image
input_image_open = Image.open(input_image)

# Remove background (output will be in RGBA mode)
output_image = remove(input_image_open)

# Convert RGBA to RGB before saving as JPEG
final_image = output_image.convert("RGB")

# Save as JPEG
final_image.save("shofikul-output-image.jpg")

print('process completed...')

'''