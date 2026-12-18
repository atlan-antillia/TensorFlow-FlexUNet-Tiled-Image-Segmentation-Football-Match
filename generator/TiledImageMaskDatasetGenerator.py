# Copyright 2026 antillia.com Toshiyuki Arai
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# 2026/12/18
# TiledImageMaskDatasetGenerator.py

import os
import sys
import shutil
import h5py

import cv2
import numpy as np
from PIL import Image
import glob
import numpy as np
import math
from scipy.ndimage import map_coordinates
from scipy.ndimage import gaussian_filter
import traceback

class TiledImageMaskDatasetGenerator:

  def __init__(self, size=512):
     self.W     = size
     self.H     = size
     self.RESIZE=(size*4, size*2)
     self.file_format = ".png"
     self.seed = 137
     
  def generate(self, images_dir, masks_dir, output_images_dir, output_masks_dir):
    self.output_images_dir = output_images_dir
    self.output_masks_dir  = output_masks_dir

    image_files = sorted(glob.glob(images_dir + "/*).jpg"))
    mask_files  = sorted(glob.glob(masks_dir  + "/*_fuse.png"))
    num = len(image_files)

    for i in range(num):
      image = cv2.imread(image_files[i])
      mask  = cv2.imread(mask_files[i])
      self.split_mask_to_tiles (mask,  output_masks_dir,  10001+ i)
      self.split_image_to_tiles(image, output_images_dir, 10001+ i)
  

  def split_mask_to_tiles(self, image, output_dir, index):
     h, w = image.shape[:2]
     print("--- image shape h {}  w {}".format(h, w))
     rh = (h + self.H-2) // self.H
     rw = (w + self.W-2) // self.W
     print( "-- rh {}   hr {}".format(rh, rw))    
     cv_expanded = cv2.resize(image, (self.W * rw, self.H * rh))
     expanded = self.cv2pil(cv_expanded)
     split_size = self.H
     for j in range(rh):
        for i in range(rw):
          left  = split_size * i
          upper = split_size * j
          right = left  + split_size
          lower = upper + split_size
          
          cropbox = (left,  upper, right, lower )
          # Crop a region specified by the cropbox from the whole image to create a tiled image segmentation.      
          cropped = expanded.crop(cropbox)
          mask = self.pil2cv(cropped)
          cropped_image_filename = str(index) + "_" + str(j) + "x" + str(i) + self.file_format
          if mask.any():
            output_filepath  = os.path.join(output_dir,  cropped_image_filename) 
            cropped.save(output_filepath)
            print("Saved", output_filepath)
     
          else:
             print("Skipped ---- empty mask")

  def split_image_to_tiles(self, image, output_dir, index):
     h, w = image.shape[:2]
     print("--- image shape h {}  w {}".format(h, w))
     rh = (h + self.H-2) // self.H
     rw = (w + self.W-2) // self.W
     print( "-- rh {}   hr {}".format(rh, rw))    
     cv_expanded = cv2.resize(image, (self.W * rw, self.H * rh))
     expanded = self.cv2pil(cv_expanded)
     split_size = self.H
     for j in range(rh):
        for i in range(rw):
          left  = split_size * i
          upper = split_size * j
          right = left  + split_size
          lower = upper + split_size
          
          cropbox = (left,  upper, right, lower )
          # Crop a region specified by the cropbox from the whole image to create a tiled image segmentation.      
          cropped = expanded.crop(cropbox)
          
          cropped_image_filename = str(index) + "_" + str(j) + "x" + str(i) + self.file_format
          
          output_filepath  = os.path.join(output_dir,  cropped_image_filename) 
          output_mask_file = os.path.join(self.output_masks_dir,  cropped_image_filename)
          if os.path.exists(output_mask_file) :
            cropped.save(output_filepath)
            print("Saved", output_filepath)
            #if self.augmentation:
            #  cv_image = self.pil2cv(image)
            #  self.augment(cv_image, cropped_image_filename, output_dir,  border=(0, 0, 0), mask=True)
          else:
             print("Skipped----")

  def cv2pil(self, image):
    new_image = image.copy()
    if new_image.ndim == 2:
        pass
    elif new_image.shape[2] == 3: 
        new_image = cv2.cvtColor(new_image, cv2.COLOR_BGR2RGB)
    elif new_image.shape[2] == 4: 
        new_image = cv2.cvtColor(new_image, cv2.COLOR_BGRA2RGBA)
    new_image = Image.fromarray(new_image)
    return new_image
  
  def pil2cv(self, image):
    new_image = np.array(image, dtype=np.uint8)
    if new_image.ndim == 2: 
        pass
    elif new_image.shape[2] == 3: 
        new_image = cv2.cvtColor(new_image, cv2.COLOR_RGB2BGR)
    elif new_image.shape[2] == 4: 
        new_image = cv2.cvtColor(new_image, cv2.COLOR_RGBA2BGRA)
    return new_image
  

if __name__ == "__main__":
  try:
   
    output_dir        = "./Tiled-Football"
    output_images_dir = "./Tiled-Football/images"
    output_masks_dir  = "./Tiled-Football/masks"
  
    if os.path.exists(output_dir):
      shutil.rmtree(output_dir)
    os.makedirs(output_dir)
    os.makedirs(output_images_dir)
    os.makedirs(output_masks_dir)

    images_dir = "./Football/images/"
    masks_dir  = "./Football/images/"

    generator = TiledImageMaskDatasetGenerator()
    generator.generate(images_dir, masks_dir, 
                        output_images_dir, 
                        output_masks_dir)
  except:
    traceback.print_exc()


