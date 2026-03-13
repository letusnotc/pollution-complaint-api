from services.image_verifier import verify_scene

image_path = "testt.png"   # put one test image in root folder
category = "water pollution"

result = verify_scene(image_path, category)

print(result)