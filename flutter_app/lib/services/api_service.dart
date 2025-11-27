import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;

import '../models/article.dart';

class ApiService {
  static const String baseUrl = 'http://localhost:8000';

  static Future<List<Article>> getArticles() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/articles/'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        final List<dynamic> jsonList = json.decode(response.body);
        return jsonList.map((json) => Article.fromJson(json)).toList();
      } else {
        throw Exception('Failed to load articles: ${response.statusCode}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<Article> createArticle(CreateArticle article) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/articles/'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode(article.toJson()),
      );

      if (response.statusCode == 201) {
        return Article.fromJson(json.decode(response.body));
      } else {
        throw Exception('Failed to create article: ${response.body}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<Article> createArticleWithImage(CreateArticle article, File imageFile) async {
    try {
      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/articles/with-image/'),
      );

      request.fields['title'] = article.title;
      request.fields['content'] = article.content;
      request.fields['author'] = article.author;

      request.files.add(await http.MultipartFile.fromPath('image', imageFile.path));

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();

      if (response.statusCode == 201) {
        return Article.fromJson(json.decode(responseBody));
      } else {
        throw Exception('Failed to create article with image: $responseBody');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<void> uploadImageToArticle(int articleId, File imageFile) async {
    try {
      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/articles/$articleId/upload-image'),
      );

      request.files.add(
        await http.MultipartFile.fromPath('image', imageFile.path),
      );

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();

      if (response.statusCode != 200) {
        throw Exception('Failed to upload image: $responseBody');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<void> deleteArticle(int articleId) async {
    try {
      final response = await http.delete(
        Uri.parse('$baseUrl/articles/$articleId'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode != 200) {
        throw Exception('Failed to delete article: ${response.body}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<void> deleteArticleImage(int articleId) async {
    try {
      final response = await http.delete(
        Uri.parse('$baseUrl/articles/$articleId/image'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode != 200) {
        throw Exception('Failed to delete image: ${response.body}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<void> uploadVideoToArticle(int articleId, File videoFile) async {
    try {
      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/articles/$articleId/upload-video'),
      );

      request.files.add(
        await http.MultipartFile.fromPath('video', videoFile.path),
      );

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();

      if (response.statusCode != 200) {
        throw Exception('Failed to upload video: $responseBody');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<void> deleteArticleVideo(int articleId) async {
    try {
      final response = await http.delete(
        Uri.parse('$baseUrl/articles/$articleId/video'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode != 200) {
        throw Exception('Failed to delete video: ${response.body}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  static Future<Article> createArticleWithMedia(
    CreateArticle article,
    File? imageFile,
    File? videoFile,
  ) async {
    try {
      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/articles/with-media/'),
      );

      request.fields['title'] = article.title;
      request.fields['content'] = article.content;
      request.fields['author'] = article.author;

      if (imageFile != null) {
        request.files.add(
          await http.MultipartFile.fromPath('image', imageFile.path),
        );
      }

      if (videoFile != null) {
        request.files.add(
          await http.MultipartFile.fromPath('video', videoFile.path),
        );
      }

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();

      if (response.statusCode == 201) {
        return Article.fromJson(json.decode(responseBody));
      } else {
        throw Exception('Failed to create article with media: $responseBody');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }
}
