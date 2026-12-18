<h2>TensorFlow-FlexUNet-Tiled-Image-Segmentation-Football-Match(2026/12/19)</h2>
Toshiyuki Arai<br>
Software Laboratory antillia.com<br><br>
This is the first experiment of Image Segmentation for <b>Football Match</b> based on our 
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">TensorFlowFlexUNet</a> 
(TensorFlow Flexible UNet Image Segmentation Model for Multiclass), 
and a 512x512-pixels PNG 
<a href="https://drive.google.com/file/d/1IF1ENjNQrpZtSlkpwPv9LUV9kIZbTCCw/view?usp=sharing">
<b>Tiled-Football-ImageMask-Dataset.zip</b></a> (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>), 
which was derived by us from the Kaggle dataset<br><br>
<a href="https://www.kaggle.com/datasets/sadhliroomyprime/football-semantic-segmentation/data">
<b>Football (Semantic Segmentation)</b></a> by Sadhli Roomy and 5 collaborators.
<br><br>
<b>Divide-and-Conquer Strategy</b><br>
Since the images and masks in 
<a href="https://www.kaggle.com/datasets/sadhliroomyprime/football-semantic-segmentation/data">
<b>Football (Semantic Segmentation)</b></a> are very large (1920x1080 pixels),
we adopted the following <b>Divide-and-Conquer Strategy</b> for building our segmentation model.
<br><br>
<b>1. Generate Tiled Image and Mask Dataset</b><br>
We generated an upscaled image and mask dataset of 2048x1024-pixels from the original JPG images and PNG fuse mask files 
of <b>Football</b> dataset
, and then generated a 512x512-pixels tiledly-split PNG ImageMask dataset from the resized one 
 by using a Python script <a href="./generator/TiledImageMaskDatasetGenerator.py">TiledImageMaskDatasetGenerator.py</a>.
<br><br>
<b>2. Train FlexUNet Model by Tiled ImageMask Dataset</b><br>
We trained and validated the TensorFlowFlexUNet model by using the Tiled-Football-ImageMask-Dataset.
<br>
<br>
<b>3. Apply Tiled Image Segmentation Method</b><br>
We applied our Tiled-Image Segmentation inference (prediction) method to segment Football images
 for an upscaled mini_test images of 2048x1024 pixels.<br><br>
<hr>
<b>Actual Tiled Image Segmentation for Tiled-Football Images of 2048x1024 pixels </b><br>
As shown below, the inferred masks predicted by our segmentation model trained by the dataset appear similar 
to the ground truth masks, but differ in the details.
<br><br>
<table >
<tr>
<th>Input: image</th>
<th>Mask (ground_truth)</th>
<th>Prediction: tiled_inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(1).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(1).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(1).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(26).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(26).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(26).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(40).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(40).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(40).png" width="320" height="auto"></td>
</tr>
</table>
<br>
<a id="color-class-mapping-table"><b>Class color mapping table</b></a><br><br>
<table border=1 style='border-collapse:collapse;' cellpadding='5'>
<tr><th>Indexed Color</th><th>Color</th><th>RGB</th><th>Class</th></tr>
<tr><td>1</td><td with='80' height='auto'><img src='./color_class_mapping/Ground.png' widith='40' height='25'></td><td>(137, 126, 126)</td><td>Ground</td></tr>
<tr><td>2</td><td with='80' height='auto'><img src='./color_class_mapping/Advertisement.png' widith='40' height='25'></td><td>(27, 71, 151)</td><td>Advertisement</td></tr>
<tr><td>3</td><td with='80' height='auto'><img src='./color_class_mapping/Audience.png' widith='40' height='25'></td><td>(111, 48, 253)</td><td>Audience</td></tr>
<tr><td>4</td><td with='80' height='auto'><img src='./color_class_mapping/Football Bar.png' widith='40' height='25'></td><td>(255, 0, 29)</td><td>Football Bar</td></tr>
<tr><td>5</td><td with='80' height='auto'><img src='./color_class_mapping/Team A.png' widith='40' height='25'></td><td>(255, 160, 1)</td><td>Team A</td></tr>
<tr><td>6</td><td with='80' height='auto'><img src='./color_class_mapping/Goalkeeper A.png' widith='40' height='25'></td><td>(255, 159, 0)</td><td>Goalkeeper A</td></tr>
<tr><td>7</td><td with='80' height='auto'><img src='./color_class_mapping/Team B.png' widith='40' height='25'></td><td>(254, 233, 3)</td><td>Team B</td></tr>
<tr><td>8</td><td with='80' height='auto'><img src='./color_class_mapping/Goalkeeper B.png' widith='40' height='25'></td><td>(255, 235, 0)</td><td>Goalkeeper B</td></tr>
<tr><td>9</td><td with='80' height='auto'><img src='./color_class_mapping/Referee.png' widith='40' height='25'></td><td>(238, 171, 171)</td><td>Referee</td></tr>
<tr><td>10</td><td with='80' height='auto'><img src='./color_class_mapping/Football.png' widith='40' height='25'></td><td>(201, 19, 223)</td><td>Football</td></tr>
</table>
<br>
<hr>
<br>
<h3>1  Dataset Citation</h3>
The dataset used here was derived from the Kaggle dataset<br><br>
<a href="https://www.kaggle.com/datasets/sadhliroomyprime/football-semantic-segmentation/data">
<b>Football (Semantic Segmentation)</b></a> by Sadhli Roomy and 5 collaborators.
<br><br>
The following explanation was taken from the website above.
<br><br>
<b>About Dataset</b><br>
DEDICATING THIS FULL SEMANTIC DATASET TO THE ONGOING FIFA 2022 IN QATAR.
<br><br>
The 100 frames are taken at every 12th frame (with some blurred frames and outliers replaced) from the match between Real Madrid and Manchester United from open media. The dataset is appropriate for training detection models in respect to sports analytics, of course biased towards soccer.
<br><br>
The source data was collected from the UEFA Super Cup match between Real Madrid and Manchester United in 2017 (Highlights).
<br><br>
11 standard classes are used which includes: Goal Bar, Referee, Advertisement, Ground, Ball, Coaches & Officials, Audience, Goalkeeper A, Goalkeeper B, Team A, and Team B.
<br>
<br>
We used SuperAnnotate’s pixel editor to label and classify the images following instance segmentation principles. Export was made in COCO with fused labels to optimise interoperability and visual understanding
<br><br>
Dataset is created by Acme AI Ltd. (www.acmeai.tech) and is #openaccess
<br><br>
<b>License</b><br>
<a href="https://creativecommons.org/licenses/by/4.0/">Attribution 4.0 International (CC BY 4.0)</a>
<br>
<br>
<h3>
2. Tiled-Football ImageMask Dataset
</h3>
 If you would like to train this Tiled-Football Segmentation model by yourself,
please down load our dataset <a href="https://drive.google.com/file/d/1IF1ENjNQrpZtSlkpwPv9LUV9kIZbTCCw/view?usp=sharing">
<b>Tiled-Football-ImageMask-Dataset.zip</b> (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>) 
</a> on the google drive,
expand the downloaded, and put it under <b>./dataset/</b> to be:
<pre>
./dataset
└─Tiled-Football
    ├─test
    │   ├─images
    │   └─masks
    ├─train
    │   ├─images
    │   └─masks
    └─valid
        ├─images
        └─masks
</pre>
<br>
<b>Tiled-Football Statistics</b><br>
<img src ="./projects/TensorFlowFlexUNet/Tiled-Football/Tiled-Football_Statistics.png" width="512" height="auto"><br>
<br>
As shown above, the number of images of train and valid datasets is large enough to use for a training set of our segmentation model.
<br><br>
<b>Train_images_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/train_images_sample.png" width="1024" height="auto">
<br>
<b>Train_masks_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/train_masks_sample.png" width="1024" height="auto">
<br>
<h3>
3. Train TensorflowFlexUNet Model
</h3>
 We trained Tiled-Football TensorFlowFlexUNet Model by using the 
<a href="./projects/TensorFlowFlexUNet/Tiled-Football/train_eval_infer.config"> <b>train_eval_infer.config</b></a> file. <br>
Please move to ./projects/TensorFlowFlexUNet/Tiled-Football and run the following bat file.<br>
<pre>
>1.train.bat
</pre>
, which simply runs the following command.<br>
<pre>
>python ../../../src/TensorFlowFlexUNetTrainer.py ./train_eval_infer.config
</pre>
<hr>
<b>Model parameters</b><br>
Defined a small <b>base_filters=16</b> and a large <b>base_kernels=(11,11)</b> for the first Conv Layer of Encoder Block of 
<a href="./src/TensorFlowFlexUNet.py">TensorFlowFlexUNet.py</a> 
and a large num_layers (including a bridge between Encoder and Decoder Blocks).
<pre>
[model]
image_width    = 512
image_height   = 512
image_channels = 3
input_normalize = True
normalization  = False
num_classes    = 11
base_filters   = 16
base_kernels  = (11,11)
num_layers    = 8
dropout_rate   = 0.05
dilation       = (1,1)
</pre>
<b>Learning rate</b><br>
Defined a small learning rate.  
<pre>
[model]
learning_rate  = 0.00007
</pre>
<b>Loss and metrics functions</b><br>
Specified "categorical_crossentropy" and "dice_coef_multiclass".<br>
<pre>
[model]
loss           = "categorical_crossentropy"
metrics        = ["dice_coef_multiclass"]
</pre>
<b >Learning rate reducer callback</b><br>
Enabled learing_rate_reducer callback, and a small reducer_patience.
<pre> 
[train]
learning_rate_reducer = True
reducer_factor     = 0.5
reducer_patience   = 4
</pre>
<b>Early stopping callback</b><br>
Enabled early stopping callback with patience parameter.
<pre>
[train]
patience      = 10
</pre>
<b>RGB color map</b><br>
Used the class_color mapping  table in 
<a href="https://github.com/riderman10000/segmentation-exp">segmentation-exp</a> by 
Rhimesh Lwagun.<br>
RGB color map dict for Tiled-Football 1+10 classes.<br>
<a href="#color-class-mapping-table">Color class mapping table</a>
<pre>
[mask]
mask_file_format = ".png"
;Tiled-Football 1+10 classes
rgb_map = {(0,0,0):0, (137, 126, 126):1, (27, 71, 151):2, (111, 48, 253):3, (255, 0, 29):4, (255, 160, 1):5, \
           (255, 159, 0):6, (254, 233, 3):7,  (255, 235, 0):8, (238, 171, 171):9, (201, 19, 223):10 }
</pre>
<b>Epoch change inference callbacks</b><br>
Enabled epoch_change_infer callback.<br>
<pre>
[train]
epoch_change_infer          = False
epoch_change_infer_dir      =  "./epoch_change_infer"
epoch_change_tiled_infer    = True
epoch_change_tiled_infer_dir= "./epoch_change_tiled_infer"
</pre>
By using this epoch_change_tiled_infer callback, on every epoch_change, the tiled inference procedure can be called
 for 6 images in <b>mini_test</b> folder. This will help you confirm how the predicted mask changes 
 at each epoch during your training process.<br> <br> 
<b>Epoch_change_inference output at starting (1,2,3,4,5)</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/epoch_change_infer_at_start.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at middlepoint (23,24,25,26,27)</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/epoch_change_infer_at_middle.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at ending (49,50,51,52,53)</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/epoch_change_infer_at_end.png" width="1024" height="auto"><br>

<br>
In this experiment, the training process was stopped at epoch 53 by EarlyStoppingCallback.<br><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/train_console_output_at_epoch53.png" width="1024" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/Tiled-Football/eval/train_metrics.csv">train_metrics.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/eval/train_metrics.png" width="520" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/Tiled-Football/eval/train_losses.csv">train_losses.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/eval/train_losses.png" width="520" height="auto"><br>
<br>
<h3>
4. Evaluation
</h3>
Please move to a <b>./projects/TensorFlowFlexUNet/Tiled-Football</b> folder, 
and run the following bat file to evaluate TensorflowFlexUNet model for Tiled-Football.<br>
<pre>
>./2.evaluate.bat
</pre>
This bat file simply runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetEvaluator.py  ./train_eval_infer.config
</pre>
Evaluation console output:<br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/evaluate_console_output_at_epoch53.png" width="1024" height="auto">
<br><br>Image-Segmentation-Tiled-Football

<a href="./projects/TensorFlowFlexUNet/Tiled-Football/evaluation.csv">evaluation.csv</a><br>
The loss (categorical_crossentropy) to the tiledly split <b>Tiled-Football/test</b> was not low, but dice_coef_multiclass  high as shown below.
<br>
<pre>
categorical_crossentropy,0.1406
dice_coef_multiclass,0.944
</pre>
<br>
<h3>5. Inference</h3>
Please move to a <b>./projects/TensorFlowFlexUNet/Tiled-Football</b> folder, and run the following bat file to infer segmentation regions for images by the Trained-TensorflowFlexUNet model for Tiled-Football.<br>
<pre>
>./4.tiled_infer.bat
</pre>
This simply runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetTiledInferencer.py ./train_eval_infer.config
</pre>
<hr>
<b>mini_test_images</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/mini_test_images.png" width="1024" height="auto"><br>
<b>mini_test_mask(ground_truth)</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/mini_test_masks.png" width="1024" height="auto"><br>
<hr>
<b>Tiled Inferred test masks</b><br>
<img src="./projects/TensorFlowFlexUNet/Tiled-Football/asset/mini_test_output_tiled.png" width="1024" height="auto"><br>
<br>
<hr>
<b>Enlarged images and masks for Tiled-Football  Images of 2048x1024 pixels</b><br>
As shown below, the inferred masks predicted by our segmentation model trained by the dataset appear similar 
to the ground truth masks, but differ in the details.
<br>
<br>
<a href="#color-class-mapping-table">Color class mapping table</a>
<br><br>
<table>
<tr>
<th>Input: image</th>
<th>Mask (ground_truth)</th>
<th>Prediction: tiled_inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(2).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(2).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(2).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(17).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(17).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(17).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(18).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(18).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(18).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(35).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(35).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(35).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(40).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(40).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(40).png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/images/Frame_1__(41).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test/masks/Frame_1__(41).png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/Tiled-Football/mini_test_output_tiled/Frame_1__(41).png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>
References
</h3>
<b>1. segmentation-exp</b><br>
Rhimesh Lwagun<br>
<a href="https://github.com/riderman10000/segmentation-exp">
https://github.com/riderman10000/segmentation-exp</a>
<br><br>
<b>2. TensorFlow-FlexUNet-Tiled-Image-Segmentation-Teeth-X-Ray </b><br>
Toshiyuki Arai <br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Tiled-Image-Segmentation-Teeth-X-Ray">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Tiled-Image-Segmentation-Teeth-X-Ray
</a>
<br><br>
<b>3. TensorFlow-FlexUNet-Tiled-Image-Segmentation-FIVES-Retinal-Vessel</b><br>
Toshiyuki Arai <br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Tiled-Image-Segmentation-FIVES-Retinal-Vessel">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Tiled-Image-Segmentation-FIVES-Retinal-Vessel
</a>
<br><br>
<b>4. TensorFlow-FlexUNet-Image-Segmentation-Model</b><br>
Toshiyuki Arai <br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model
</a>
<br>
<br>
