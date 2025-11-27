import 'dart:io';

import 'package:article_crud_app/models/article.dart';
import 'package:article_crud_app/services/api_service.dart';
import 'package:article_crud_app/widgets/create_article_form.dart';
import 'package:article_crud_app/widgets/upload_image_form.dart';
import 'package:article_crud_app/widgets/upload_video_form.dart';
import 'package:flutter/material.dart';

class ArticleCrudScreen extends StatefulWidget {
  const ArticleCrudScreen({super.key});

  @override
  State<ArticleCrudScreen> createState() => _ArticleCrudScreenState();
}

class _ArticleCrudScreenState extends State<ArticleCrudScreen> {
  Future<void> createArticle(CreateArticle article, File? imageFile) async {
    try {
      Article newArticle;
      if (imageFile != null) {
        newArticle = await ApiService.createArticleWithImage(article, imageFile);
      } else {
        newArticle = await ApiService.createArticle(article);
      }

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('✅ Article created successfully! ID: ${newArticle.id}'),
            backgroundColor: Colors.green,
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('❌ Error: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    }
  }

  Future<void> uploadImageToArticle(int articleId, File imageFile) async {
    try {
      await ApiService.uploadImageToArticle(articleId, imageFile);

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('✅ Image uploaded successfully to article $articleId!'),
            backgroundColor: Colors.green,
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('❌ Error: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    }
  }

  Future<void> uploadVideoToArticle(int articleId, File videoFile) async {
    try {
      await ApiService.uploadVideoToArticle(articleId, videoFile);

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('✅ Video uploaded successfully to article $articleId!'),
            backgroundColor: Colors.green,
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('❌ Error: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Article CRUD Screen'),
      ),
      body: _buildBody(),
    );
  }

  _buildBody() {
    return SingleChildScrollView(
      child: Column(
        children: [
          // Create Article Form
          CreateArticleForm(
            onSubmit: createArticle,
          ),
          const SizedBox(height: 16),

          // Upload Image Form
          UploadImageForm(
            onSubmit: uploadImageToArticle,
          ),
          const SizedBox(height: 16),

          // Upload Video Form
          UploadVideoForm(
            onSubmit: uploadVideoToArticle,
          ),
          const SizedBox(height: 16),
        ],
      ),
    );
  }
}
