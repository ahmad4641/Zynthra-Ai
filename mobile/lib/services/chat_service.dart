import 'dart:convert';
import 'package:http/http.dart' as http;
import '../config/api_config.dart';
import 'auth_service.dart';

class ChatMessageResult {
  final String chatId;
  final String reply;
  final String modelUsed;

  ChatMessageResult({required this.chatId, required this.reply, required this.modelUsed});
}

class ChatService {
  final AuthService _auth = AuthService();

  Future<ChatMessageResult> sendMessage(String message, {String? chatId, String model = 'auto'}) async {
    final token = await _auth.getToken();

    final res = await http.post(
      Uri.parse('${ApiConfig.baseUrl}/chat/send'),
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer $token',
      },
      body: jsonEncode({
        'message': message,
        'chat_id': chatId,
        'model': model,
      }),
    );

    if (res.statusCode != 200) {
      throw Exception('Failed to send message');
    }

    final data = jsonDecode(res.body);
    return ChatMessageResult(
      chatId: data['chat_id'],
      reply: data['reply'],
      modelUsed: data['model_used'] ?? 'unknown',
    );
  }

  Stream<String> streamMessage(String message, {String? chatId, String model = 'auto'}) async* {
    final token = await _auth.getToken();
    final request = http.Request('POST', Uri.parse('${ApiConfig.baseUrl}/chat/stream'));
    request.headers.addAll({
      'Content-Type': 'application/json',
      'Authorization': 'Bearer $token',
    });
    request.body = jsonEncode({
      'message': message,
      'chat_id': chatId,
      'model': model,
    });

    final client = http.Client();
    try {
      final response = await client.send(request);
      if (response.statusCode != 200) {
        throw Exception('Stream failed');
      }
      
      await for (final chunk in response.stream.transform(utf8.decoder).transform(const LineSplitter())) {
        if (chunk.startsWith('data: ')) {
          final dataStr = chunk.substring(6);
          if (dataStr == '[DONE]') break;
          yield dataStr;
        }
      }
    } finally {
      client.close();
    }
  }

  Future<List<Map<String, dynamic>>> getHistory(String chatId) async {
    final token = await _auth.getToken();

    final res = await http.get(
      Uri.parse('${ApiConfig.baseUrl}/chat/history/$chatId'),
      headers: {'Authorization': 'Bearer $token'},
    );

    if (res.statusCode != 200) return [];
    final List data = jsonDecode(res.body);
    return data.cast<Map<String, dynamic>>();
  }
}
