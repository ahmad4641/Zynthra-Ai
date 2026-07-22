import 'dart:convert';
import 'package:flutter/material.dart';
import '../services/chat_service.dart';
import '../models/chat_message.dart';

class ChatScreen extends StatefulWidget {
  const ChatScreen({super.key});

  @override
  State<ChatScreen> createState() => _ChatScreenState();
}

class _ChatScreenState extends State<ChatScreen> {
  final ChatService _chatService = ChatService();
  final TextEditingController _controller = TextEditingController();
  final List<ChatMessageModel> _messages = [];
  String? _chatId;
  bool _loading = false;
  
  Future<void> _handleSend() async {
    final text = _controller.text.trim();
    if (text.isEmpty) return;

    setState(() {
      _messages.add(ChatMessageModel(role: 'user', text: text));
      _controller.clear();
      _loading = true;
    });

    try {
      final stream = _chatService.streamMessage(text, chatId: _chatId);
      final msgIndex = _messages.length;
      setState(() {
        _messages.add(ChatMessageModel(role: 'assistant', text: ''));
        _loading = false;
      });

      await for (final chunkStr in stream) {
        try {
          final chunk = jsonDecode(chunkStr);
          if (chunk['type'] == 'content') {
            setState(() {
              _messages[msgIndex].text += chunk['data'];
            });
          } else if (chunk['type'] == 'tool_calls') {
             setState(() {
                final toolNames = (chunk['data'] as List).map((t) => t['function']['name']).join(', ');
                _messages[msgIndex].text += '\n\n*Used tools: $toolNames*\n\n';
             });
          } else if (chunk['type'] == 'metadata') {
             setState(() {
                _chatId = chunk['data']['chat_id'];
             });
          }
        } catch (e) {
          // Ignore parsing errors for single chunks
        }
      }
    } catch (e) {
      setState(() {
        _messages.add(ChatMessageModel(role: 'assistant', text: 'Something went wrong. Try again.'));
      });
    } finally {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF0B0B12),
      appBar: AppBar(
        title: const Text('Zynthra AI'),
        backgroundColor: const Color(0xFF0B0B12),
      ),
      body: Column(
        children: [
          Expanded(
            child: ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: _messages.length + (_loading ? 1 : 0),
              itemBuilder: (context, i) {
                if (i == _messages.length && _loading) {
                  return const Padding(
                    padding: EdgeInsets.symmetric(vertical: 8),
                    child: Text('Zynthra AI is thinking...', style: TextStyle(color: Colors.grey)),
                  );
                }
                final msg = _messages[i];
                final isUser = msg.role == 'user';
                return Align(
                  alignment: isUser ? Alignment.centerRight : Alignment.centerLeft,
                  child: Container(
                    margin: const EdgeInsets.symmetric(vertical: 6),
                    padding: const EdgeInsets.all(14),
                    constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.75),
                    decoration: BoxDecoration(
                      color: isUser ? Colors.blue.shade700 : Colors.white10,
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(msg.text, style: const TextStyle(color: Colors.white)),
                        if (msg.model != null)
                          Padding(
                            padding: const EdgeInsets.only(top: 4),
                            child: Text('via ${msg.model}', style: const TextStyle(color: Colors.grey, fontSize: 11)),
                          ),
                      ],
                    ),
                  ),
                );
              },
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(12),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _controller,
                    style: const TextStyle(color: Colors.white),
                    decoration: InputDecoration(
                      hintText: 'Ask anything...',
                      hintStyle: const TextStyle(color: Colors.grey),
                      filled: true,
                      fillColor: Colors.white10,
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(24),
                        borderSide: BorderSide.none,
                      ),
                      contentPadding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
                    ),
                    onSubmitted: (_) => _handleSend(),
                  ),
                ),
                const SizedBox(width: 8),
                CircleAvatar(
                  backgroundColor: Colors.blue.shade700,
                  child: IconButton(
                    icon: const Icon(Icons.arrow_upward, color: Colors.white),
                    onPressed: _loading ? null : _handleSend,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
