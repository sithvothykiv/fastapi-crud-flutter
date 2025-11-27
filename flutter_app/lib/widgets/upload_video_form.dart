import 'dart:io';
import 'package:flutter/material.dart';
import 'package:file_picker/file_picker.dart';

class UploadVideoForm extends StatefulWidget {
  final Function(int, File) onSubmit;

  const UploadVideoForm({
    super.key,
    required this.onSubmit,
  });

  @override
  State<UploadVideoForm> createState() => _UploadVideoFormState();
}

class _UploadVideoFormState extends State<UploadVideoForm> {
  final _formKey = GlobalKey<FormState>();
  final _articleIdController = TextEditingController();
  File? _selectedVideo;
  String? _videoFileName;
  bool _isSubmitting = false;

  @override
  void dispose() {
    _articleIdController.dispose();
    super.dispose();
  }

  Future<void> _pickVideo() async {
    final result = await FilePicker.platform.pickFiles(
      type: FileType.video,
      allowMultiple: false,
    );

    if (result != null && result.files.isNotEmpty) {
      setState(() {
        _selectedVideo = File(result.files.first.path!);
        _videoFileName = result.files.first.name;
      });
    }
  }

  Future<void> _removeVideo() async {
    setState(() {
      _selectedVideo = null;
      _videoFileName = null;
    });
  }

  Future<void> _submitForm() async {
    if (_formKey.currentState!.validate() && _selectedVideo != null) {
      setState(() {
        _isSubmitting = true;
      });

      try {
        final articleId = int.parse(_articleIdController.text.trim());
        await widget.onSubmit(articleId, _selectedVideo!);

        // Clear form on success
        _articleIdController.clear();
        setState(() {
          _selectedVideo = null;
          _videoFileName = null;
        });
      } finally {
        setState(() {
          _isSubmitting = false;
        });
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                '🎬 Upload Video to Existing Article',
                style: TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _articleIdController,
                decoration: const InputDecoration(
                  labelText: 'Article ID',
                  border: OutlineInputBorder(),
                ),
                keyboardType: TextInputType.number,
                validator: (value) {
                  if (value == null || value.trim().isEmpty) {
                    return 'Please enter an article ID';
                  }
                  if (int.tryParse(value.trim()) == null) {
                    return 'Please enter a valid number';
                  }
                  return null;
                },
              ),
              const SizedBox(height: 16),

              // Video selection
              Row(
                children: [
                  ElevatedButton.icon(
                    onPressed: _pickVideo,
                    icon: const Icon(Icons.video_library),
                    label: const Text('Select Video'),
                  ),
                  if (_selectedVideo != null) ...[
                    const SizedBox(width: 12),
                    ElevatedButton.icon(
                      onPressed: _removeVideo,
                      icon: const Icon(Icons.clear),
                      label: const Text('Remove'),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: Colors.grey,
                      ),
                    ),
                  ],
                ],
              ),

              if (_selectedVideo != null) ...[
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.blue.shade50,
                    border: Border.all(color: Colors.blue.shade200),
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Row(
                    children: [
                      const Icon(Icons.video_file, color: Colors.blue),
                      const SizedBox(width: 8),
                      Expanded(
                        child: Text(
                          _videoFileName ?? 'Video selected',
                          style: const TextStyle(fontWeight: FontWeight.bold),
                        ),
                      ),
                    ],
                  ),
                ),
              ],

              const SizedBox(height: 16),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: (_isSubmitting || _selectedVideo == null) ? null : _submitForm,
                  child: _isSubmitting
                      ? const Row(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            SizedBox(
                              width: 20,
                              height: 20,
                              child: CircularProgressIndicator(strokeWidth: 2),
                            ),
                            SizedBox(width: 8),
                            Text('Uploading...'),
                          ],
                        )
                      : const Text('Upload Video'),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
