class ChatMessageModel {
  final String role;
  String text;
  final String? model;

  ChatMessageModel({required this.role, required this.text, this.model});
}
