import 'package:flutter/material.dart';
import 'package:cached_network_image/cached_network_image.dart';
import 'package:intl/intl.dart';
import '../models/article.dart';
import '../services/api_service.dart';

class ArticleCard extends StatelessWidget {
  final Article article;
  final VoidCallback onDelete;
  final VoidCallback? onDeleteImage;
  final VoidCallback? onDeleteVideo;

  const ArticleCard({
    super.key,
    required this.article,
    required this.onDelete,
    this.onDeleteImage,
    this.onDeleteVideo,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      elevation: 2,
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              article.title,
              style: const TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 8),
            Row(
              children: [
                const Text(
                  'Author: ',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(article.author),
              ],
            ),
            const SizedBox(height: 4),
            Row(
              children: [
                const Text(
                  'ID: ',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(article.id.toString()),
              ],
            ),
            const SizedBox(height: 8),
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Content: ',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Expanded(
                  child: Text(article.content),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Row(
              children: [
                const Text(
                  'Created: ',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(
                  DateFormat('MMM d, yyyy HH:mm').format(
                    DateTime.parse(article.createdAt),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),

            // Image section
            if (article.imageUrl != null)
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  ClipRRect(
                    borderRadius: BorderRadius.circular(8),
                    child: CachedNetworkImage(
                      imageUrl: '${ApiService.baseUrl}${article.imageUrl}',
                      width: double.infinity,
                      fit: BoxFit.cover,
                      placeholder: (context, url) => Container(
                        height: 200,
                        color: Colors.grey[200],
                        child: const Center(
                          child: CircularProgressIndicator(),
                        ),
                      ),
                      errorWidget: (context, url, error) => Container(
                        height: 200,
                        color: Colors.grey[200],
                        child: const Center(
                          child: Icon(Icons.error),
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(height: 12),
                ],
              ),

            // Video section
            if (article.videoUrl != null)
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: Colors.purple.shade50,
                      border: Border.all(color: Colors.purple.shade200),
                      borderRadius: BorderRadius.circular(8),
                    ),
                    child: Row(
                      children: [
                        Icon(Icons.video_library, color: Colors.purple.shade700),
                        const SizedBox(width: 8),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'Video attached',
                                style: TextStyle(fontWeight: FontWeight.bold),
                              ),
                              Text(
                                article.videoUrl!.split('/').last,
                                style: TextStyle(
                                  fontSize: 12,
                                  color: Colors.grey[600],
                                ),
                                overflow: TextOverflow.ellipsis,
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: 12),
                ],
              ),

            if (article.imageUrl == null && article.videoUrl == null)
              const Padding(
                padding: EdgeInsets.only(bottom: 12.0),
                child: Text(
                  'No media attached',
                  style: TextStyle(
                    fontStyle: FontStyle.italic,
                    color: Colors.grey,
                  ),
                ),
              ),

            // Action buttons
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                ElevatedButton.icon(
                  onPressed: onDelete,
                  icon: const Icon(Icons.delete),
                  label: const Text('Delete Article'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.red,
                    foregroundColor: Colors.white,
                  ),
                ),
                if (onDeleteImage != null)
                  ElevatedButton.icon(
                    onPressed: onDeleteImage,
                    icon: const Icon(Icons.image_not_supported),
                    label: const Text('Delete Image'),
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.orange,
                      foregroundColor: Colors.black,
                    ),
                  ),
                if (onDeleteVideo != null)
                  ElevatedButton.icon(
                    onPressed: onDeleteVideo,
                    icon: const Icon(Icons.videocam_off),
                    label: const Text('Delete Video'),
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.purple,
                      foregroundColor: Colors.white,
                    ),
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
