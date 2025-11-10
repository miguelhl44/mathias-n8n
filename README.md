# MicroConnect Product Recommendation Chatbot

An intelligent AI-powered chatbot that helps users find the perfect MicroConnect cable or accessory from a catalog of 3,729 products across 18 categories.

## 🎯 Features

- **Semantic Search**: Understands natural language queries like "I need an HDMI cable for MacBook Pro 2017 with high quality output"
- **Intelligent Filtering**: Automatically filters by type, length, color, compatibility, connectors, and more
- **AI-Powered Recommendations**: Uses GPT-4 to analyze requirements and recommend the best matching products
- **Conversation Memory**: Maintains context across multiple messages in a conversation
- **Multi-Category Support**: Covers 18 product categories including HDMI, USB, DisplayPort, Thunderbolt, and more
- **Detailed Product Info**: Returns specifications, model numbers, and compatibility information

## 📦 What's Included

1. **products_database.json** - 3,729 products from MicroConnect catalog
2. **product_chatbot_workflow.json** - Complete n8n workflow (ready to import)
3. **MicroConnect_attributes_data_1.xlsx** - Original product data

## 🚀 Quick Start

### Step 1: Import Workflow to n8n

1. Open your n8n instance
2. Click **Workflows** → **Import**
3. Upload `product_chatbot_workflow.json`
4. The workflow will be imported with all nodes configured

### Step 2: Configure OpenAI API

1. In n8n, go to **Settings** → **Credentials**
2. Click **Add Credential** → Select **OpenAI API**
3. Enter your OpenAI API key
4. Save with name: `OpenAI API`

**Don't have an OpenAI API key?**
- Get one at: https://platform.openai.com/api-keys
- Recommended model: `gpt-4o-mini` (cost-effective, fast)
- Alternative: `gpt-4o` (more advanced reasoning)

### Step 3: Update File Path (If Needed)

If your n8n instance runs in a different environment:

1. Open the workflow
2. Edit **Load Products Database** node
3. Update the file path to match your system:
   ```javascript
   const productsData = JSON.parse(fs.readFileSync('/path/to/products_database.json', 'utf8'));
   ```

### Step 4: Activate Workflow

1. Click the **Active** toggle switch at the top right
2. The workflow is now live and ready to receive messages!

### Step 5: Get Your Webhook URL

1. Click on the **Webhook - Chat Message** node
2. Copy the **Production URL** (looks like: `https://your-n8n.com/webhook/product-chat`)

## 🧪 Testing the Chatbot

### Test with cURL

```bash
curl -X POST https://your-n8n-instance.com/webhook/product-chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I need an HDMI cable for MacBook Pro 2017 with high quality output",
    "session_id": "test-user-123"
  }'
```

### Test with JavaScript

```javascript
fetch('https://your-n8n-instance.com/webhook/product-chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    message: "I need a USB-C cable that's 2 meters long",
    session_id: "user-456"
  })
})
.then(r => r.json())
.then(data => console.log(data.response));
```

### Test with Python

```python
import requests

response = requests.post(
    'https://your-n8n-instance.com/webhook/product-chat',
    json={
        'message': 'What DisplayPort cables do you have for 4K monitors?',
        'session_id': 'python-user'
    }
)

print(response.json()['response'])
```

## 💬 Example Conversations

**Example 1: Specific Requirements**
```
User: "I need an HDMI cable for a MacBook Pro 2017 but it needs to have high quality output"

Bot: "I'd recommend the HDMI 2.0 Premium High Speed cable. This cable is perfect for your MacBook Pro 2017 because:

- It supports 4K@60Hz which ensures high quality output
- HDMI 2.0 specification with 18Gbps bandwidth
- Gold-plated connectors for optimal signal quality
- Available in multiple lengths (1m, 2m, 3m, 5m)

Model: HDMI2-02 (2 meter version)

Would you like to know about different lengths or other options?"
```

**Example 2: Vague Request**
```
User: "I need to connect my laptop to a monitor"

Bot: "I can help you find the right cable! To recommend the best option, I need a bit more information:

1. What ports does your laptop have? (HDMI, USB-C, DisplayPort, Thunderbolt?)
2. What input does your monitor support?
3. What is the resolution of your monitor? (1080p, 4K, etc.)
4. How long should the cable be?

For example, modern laptops often use USB-C or Thunderbolt 3, while monitors typically have HDMI or DisplayPort inputs."
```

**Example 3: Follow-up Questions**
```
User: "Show me USB-C cables"
Bot: "I found several USB-C cables! What will you be using it for?
- Charging a device
- Data transfer
- Video output (connecting to monitor/TV)
- All of the above

Also, what length do you need?"

User: "Data transfer, 1 meter"
Bot: "Perfect! I recommend the USB-C 3.1 Gen 2 Cable, 1m:
- Supports 10Gbps data transfer speeds
- USB 3.1 Gen 2 specification
- Durable braided cable design
- Compatible with all USB-C devices

Model: USBC-01"
```

## 🏗️ Workflow Architecture

```
┌─────────────────┐
│  User Message   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Load Products   │ ◄── products_database.json (3,729 products)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Conversation   │ ◄── In-memory storage (Redis/DB in production)
│     Memory      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  AI: Extract    │ ◄── GPT-4 extracts: category, type, length,
│  Requirements   │     color, compatibility, quality needs
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Search &       │ ◄── Filters products by requirements
│  Filter         │     Returns top 10 matches
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  AI: Recommend  │ ◄── GPT-4 analyzes matches and recommends
│  & Respond      │     best product with reasoning
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Format &       │
│  Send Response  │
└─────────────────┘
```

## 📊 Product Categories (18 Total)

1. **Audio Cables** (102 products)
2. **Cable Gender Changers** (102 products)
3. **Coaxial Cables** (47 products)
4. **DisplayPort Cables** (94 products)
5. **DVI Cables** (133 products)
6. **InfiniBand & Fibre Optic Cable** (153 products)
7. **HDMI Cables** (230 products)
8. **Internal Power Cables** (111 products)
9. **Lightning Cables** (11 products)
10. **Networking Cables** (934 products)
11. **Power Cables** (623 products)
12. **Serial Cables** (121 products)
13. **Telephone Cables** (46 products)
14. **Thunderbolt Cables** (19 products)
15. **USB Cables** (606 products)
16. **VGA Cables** (113 products)
17. **Video Cable Adapters** (194 products)
18. **Wire Connectors** (90 products)

## 🔧 Advanced Configuration

### Using Claude Instead of OpenAI

If you prefer to use Anthropic Claude:

1. In the workflow, replace both OpenAI nodes with Claude nodes
2. Update the credential references
3. Use model: `claude-3-5-sonnet-20241022` or `claude-3-haiku-20240307`

### Adding Persistent Conversation Storage

Replace in-memory storage with Redis or PostgreSQL:

```javascript
// In "Manage Conversation History" node
const { createClient } = require('redis');
const client = createClient({ url: 'redis://localhost:6379' });

// Store conversation
await client.set(`conversation:${sessionId}`, JSON.stringify(history));

// Retrieve conversation
const history = JSON.parse(await client.get(`conversation:${sessionId}`));
```

### Connecting to Messaging Platforms

#### Telegram Bot
1. Replace **Webhook** node with **Telegram Trigger**
2. Add your Telegram Bot Token
3. Replace **Respond to Webhook** with **Telegram** send message node

#### Slack Bot
1. Replace **Webhook** node with **Slack Trigger**
2. Configure Slack App credentials
3. Replace response node with **Slack** send message node

#### WhatsApp (via Twilio)
1. Replace **Webhook** node with **Twilio Trigger**
2. Configure Twilio WhatsApp sandbox
3. Use **Twilio** send message node for responses

### Performance Optimization

**For faster responses:**
- Use `gpt-4o-mini` instead of `gpt-4o` (5x faster, cheaper)
- Reduce product matches from 10 to 5 in filtering
- Cache frequent searches with Redis

**For better recommendations:**
- Use `gpt-4o` for more nuanced understanding
- Increase context window by keeping more conversation history
- Add product ratings/reviews to the database

## 📝 API Request Format

```json
{
  "message": "Your natural language query here",
  "session_id": "unique-user-identifier"
}
```

**Fields:**
- `message` (required): User's question or request
- `session_id` (optional): Identifier for conversation continuity. Use user ID, phone number, or generate UUID

## 📝 API Response Format

```json
{
  "response": "AI-generated recommendation response",
  "session_id": "user-identifier",
  "timestamp": "2024-11-10T12:00:00.000Z"
}
```

## 🎨 Customization Ideas

1. **Add product images**: Extend database with image URLs, return in response
2. **Price information**: Add pricing data, enable budget-based filtering
3. **Availability checking**: Integrate with inventory system
4. **Multi-language support**: Add translation nodes for international support
5. **Analytics tracking**: Log searches to understand popular products
6. **Shopping cart**: Add "add to cart" functionality with e-commerce integration
7. **Product comparison**: Allow users to compare 2-3 products side-by-side

## 🐛 Troubleshooting

### "Cannot read file" error
- Check file path in **Load Products Database** node
- Ensure `products_database.json` is accessible to n8n process
- Verify file permissions (readable by n8n user)

### OpenAI API errors
- Verify API key is correct and active
- Check OpenAI account has credits
- Ensure model name is correct (`gpt-4o-mini` or `gpt-4o`)

### No products found
- Check search logic in **Search & Filter Products** node
- Verify product database loaded correctly
- Test with broader search terms

### Conversation not maintained
- Ensure `session_id` is consistent across requests
- For production, implement persistent storage (Redis/DB)

## 💰 Cost Estimation

**Using GPT-4o-mini:**
- ~1,000 requests/day = ~$1-2/month
- Cost per request: ~$0.001-0.002

**Using GPT-4o:**
- ~1,000 requests/day = ~$10-15/month
- Cost per request: ~$0.01-0.015

**Optimization tips:**
- Use `gpt-4o-mini` for 80% of queries (simple searches)
- Reserve `gpt-4o` for complex multi-turn conversations
- Implement caching for common queries

## 📚 Additional Resources

- [n8n Documentation](https://docs.n8n.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [n8n Community Forum](https://community.n8n.io/)

## 🤝 Support

For questions or issues:
1. Check the Troubleshooting section above
2. Review n8n execution logs (click on workflow execution)
3. Test with the example cURL commands

## 📄 License

This workflow and dataset are for the MicroConnect product catalog.

---

**Built with n8n** 🚀
**Powered by AI** 🤖
**Ready for Production** ✅
