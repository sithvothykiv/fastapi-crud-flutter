class Article {
  final int id;
  final String title;
  final String content;
  final String author;
  final String createdAt;
  final String? imageUrl;
  final String? videoUrl;

  Article({
    required this.id,
    required this.title,
    required this.content,
    required this.author,
    required this.createdAt,
    this.imageUrl,
    this.videoUrl,
  });

  factory Article.fromJson(Map<String, dynamic> json) {
    return Article(
      id: json['id'],
      title: json['title'],
      content: json['content'],
      author: json['author'],
      createdAt: json['created_at'],
      imageUrl: json['image_url'],
      videoUrl: json['video_url'],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'title': title,
      'content': content,
      'author': author,
      'created_at': createdAt,
      'image_url': imageUrl,
      'video_url': videoUrl,
    };
  }
}

class CreateArticle {
  final String title;
  final String content;
  final String author;

  CreateArticle({
    required this.title,
    required this.content,
    required this.author,
  });

  Map<String, dynamic> toJson() {
    return {
      'title': title,
      'content': content,
      'author': author,
    };
  }
}
