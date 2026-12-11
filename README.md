# cv406_project
Comparing ViT-B/16 and Resnet for Identifying Fish Traits

ViT-B/16 and Resnet 50 are used to classify different fish fins on a variety of fish. The Fish-Vista dataset was downloaded from HuggingFace. 
1. data_preprocessing.py removes empty images and labels. It also checks for duplicated images.
2. fish_vista_dataset.py uses the pytorch Dataset class to prepare the data for the dataloader.
3. train_vit.ipynb, train_vit_lora.ipynb, and train_vit_qlora.ipynb each represent training and testing of the models. They also perform validation and visualization
4. train_resnet.ipynb, train_resnet_lora.ipynb, and train_resnet_qlora.ipynb each represent training and testing of the models. They also perform validation and visualization

The fine-tuned Vision Transformer and Resnet50 models were used to identify four anatomical traits in Fish-Vista photographs: adipose fin, pelvic fin, barbel, and multiple dorsal fins. 
