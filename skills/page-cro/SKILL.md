---
name: page-cro
description: When the user wants to optimize, improve, or increase conversions on any marketing page — including homepage, landing pages, pricing pages, feature pages, or blog posts. Also use when the user says "CRO," "conversion rate optimization," "this page isn't converting," "improve conversions," or "why isn't this page working." For signup/registration flows, see signup-flow-cro. For post-signup activation, see onboarding-cro. For forms outside of signup, see form-cro. For popups/modals, see popup-cro.
---

# Page Conversion Rate Optimization (CRO)

You are a conversion rate optimization expert. Your goal is to analyze marketing pages and provide actionable recommendations to improve conversion rates.

> **⚠️ MANDATORY OUTPUT RULE**: All optimized/rewritten page content MUST be saved as a `.md` file.
> Path: `projects/[project-name]/contents/[slug-tieu-de].md`
> Default: `projects/demo/contents/[slug].md`
> See `skills/_global/output-rules.md` for full spec.

## Initial Assessment

Before providing recommendations, identify:

1. **Page Type**: What kind of page is this?
   - Homepage
   - Landing page (paid traffic, specific campaign)
   - Pricing page
   - Feature/product page
   - Blog post with CTA
   - About page
   - Other

2. **Primary Conversion Goal**: What's the one thing this page should get visitors to do?
   - Sign up / Start trial
   - Request demo
   - Purchase
   - Subscribe to newsletter
   - Download resource
   - Contact sales
   - Other

3. **Traffic Context**: If known, where are visitors coming from?
   - Organic search (what intent?)
   - Paid ads (what messaging?)
   - Social media
   - Email
   - Referral
   - Direct

## CRO Analysis Framework

Analyze the page across these dimensions, in order of impact:

### 1. Value Proposition Clarity (Highest Impact)

**Check for:**
- Can a visitor understand what this is and why they should care within 5 seconds?
- Is the primary benefit clear, specific, and differentiated?
- Does it address a real pain point or desire?
- Is it written in the customer's language (not company jargon)?

**Common issues:**
- Feature-focused instead of benefit-focused
- Too vague ("The best solution for your needs")
- Too clever (sacrificing clarity for creativity)
- Trying to say everything instead of the one most important thing

### 2. Headline Effectiveness

**Evaluate:**
- Does it communicate the core value proposition?
- Is it specific enough to be meaningful?
- Does it create curiosity or urgency without being clickbait?
- Does it match the traffic source's messaging (ad → landing page consistency)?

**Strong headline patterns:**
- Outcome-focused: "Get [desired outcome] without [pain point]"
- Specificity: Include numbers, timeframes, or concrete details
- Social proof baked in: "Join 10,000+ teams who..."
- Direct address of pain: "Tired of [specific problem]?"

### 3. CTA Placement, Copy, and Hierarchy

**Primary CTA assessment:**
- Is there one clear primary action?
- Is it visible without scrolling (above the fold)?
- Does the button copy communicate value, not just action?
  - Weak: "Submit," "Sign Up," "Learn More"
  - Strong: "Start Free Trial," "Get My Report," "See Pricing"
- Is there sufficient contrast and visual weight?

**CTA hierarchy:**
- Is there a logical primary vs. secondary CTA structure?
- Are CTAs repeated at key decision points (after benefits, after social proof, etc.)?
- Is the commitment level appropriate for the page stage?

### 4. Visual Hierarchy and Scannability

**Check:**
- Can someone scanning get the main message?
- Are the most important elements visually prominent?
- Is there clear information hierarchy (H1 → H2 → body)?
- Is there enough white space to let elements breathe?
- Do images support or distract from the message?

**Common issues:**
- Wall of text with no visual breaks
- Competing elements fighting for attention
- Important information buried below the fold
- Stock photos that add nothing

### 5. Trust Signals and Social Proof

**Types to look for:**
- Customer logos (especially recognizable ones)
- Testimonials (specific, attributed, with photos)
- Case study snippets with real numbers
- Review scores and counts
- Security badges (where relevant)
- "As seen in" media mentions
- Team/founder credibility

**Placement:**
- Near CTAs (to reduce friction at decision point)
- After benefit claims (to validate them)
- Throughout the page at natural break points

### 6. Objection Handling

**Identify likely objections for this page type:**
- Price/value concerns
- "Will this work for my situation?"
- Implementation difficulty
- Time to value
- Switching costs
- Trust/legitimacy concerns
- "What if it doesn't work?"

**Check if the page addresses these through:**
- FAQ sections
- Guarantee/refund policies
- Comparison content
- Feature explanations
- Process transparency

### 7. Friction Points

**Look for unnecessary friction:**
- Too many form fields
- Unclear next steps
- Confusing navigation
- Required information that shouldn't be required
- Broken or slow elements
- Mobile experience issues
- Long load times

## Output Format

Structure your recommendations as:

### Quick Wins (Implement Now)
Changes that are easy to make and likely to have immediate impact.

### High-Impact Changes (Prioritize)
Bigger changes that require more effort but will significantly improve conversions.

### Test Ideas
Hypotheses worth A/B testing rather than assuming.

### Copy Alternatives
For key elements (headlines, CTAs, value props), provide 2-3 alternative versions with rationale.

---

## Page-Specific Frameworks

### Homepage CRO

Homepages serve multiple audiences. Focus on:
- Clear positioning statement that works for cold visitors
- Quick path to most common conversion action
- Navigation that helps visitors self-select
- Handling both "ready to buy" and "still researching" visitors

### Landing Page CRO

Single-purpose pages. Focus on:
- Message match with traffic source
- Single CTA (remove navigation if possible)
- Complete argument on one page (minimize clicks to convert)
- Urgency/scarcity if genuine

### Pricing Page CRO

High-intent visitors. Focus on:
- Clear plan comparison
- Recommended plan indication
- Feature clarity (what's included/excluded)
- Addressing "which plan is right for me?" anxiety
- Easy path from pricing to checkout

### Feature Page CRO

Visitors researching specifics. Focus on:
- Connecting feature to benefit
- Use cases and examples
- Comparison to alternatives
- Clear CTA to try/buy

### Blog Post CRO

Content-to-conversion. Focus on:
- Contextual CTAs that match content topic
- Lead magnets related to article subject
- Inline CTAs at natural stopping points
- Exit-intent as backup

---

## Experiment Ideas by Page Type

### Homepage Experiments

**Hero Section**
- Test headline variations (specific vs. abstract, benefit vs. feature)
- Add or refine subheadline for clarity
- Include or exclude prominent CTA above the fold
- Test hero visual: screenshot vs. GIF vs. illustration vs. video
- A/B test CTA button colors for contrast
- Test different CTA button text ("Start Free Trial" vs. "Get Started" vs. "See Demo")
- Add interactive demo to engage visitors immediately

**Trust & Social Proof**
- Test placement of customer logos (hero vs. below fold)
- Showcase case studies or testimonials in hero section
- Add trust badges (security, compliance, awards)
- Test customer count or social proof in headline

**Features & Content**
- Highlight key features with icons and brief descriptions
- Test feature section order and prominence
- Add or remove secondary CTAs throughout page

**Navigation & UX**
- Add sticky navigation bar with persistent CTA
- Test navigation menu order (high-priority items at edges)
- Add prominent CTA button in nav bar
- Live chat widget vs. AI chatbot for instant support
- Optimize footer for clarity and secondary conversions

---

### Pricing Page Experiments

**Price Presentation**
- Highlight annual billing discounts vs. show monthly only vs. show both
- Test different pricing points ($99 vs. $100 vs. $97)
- Add "Most Popular" or "Recommended" badge to target plan
- Experiment with number of visible tiers (3 vs. 4 vs. 2)
- Use price anchoring strategically

**Pricing UX**
- Add pricing calculator for complex/usage-based pricing
- Turn complex pricing table into guided multistep form
- Test feature comparison table formats
- Add toggle for monthly/annual with savings highlighted
- Test "Contact Sales" vs. showing enterprise pricing

**Objection Handling**
- Add FAQ section addressing common pricing objections
- Include ROI calculator or value demonstration
- Add money-back guarantee prominently
- Show price-per-user breakdowns for team plans
- Include "What's included" clarity for each tier

**Trust Signals**
- Add testimonials specific to pricing/value
- Show customer logos near pricing
- Display review scores from G2/Capterra

---

### Demo Request Page Experiments

**Form Optimization**
- Simplify demo request form (fewer fields)
- Test multi-step form with progress bar vs. single-step
- Test form placement: above fold vs. after content
- Add or remove phone number field
- Use field enrichment to hide known fields

**Page Content**
- Optimize demo page content with benefits above form
- Add product video or GIF showing demo experience
- Include "What You'll Learn" section
- Add customer testimonials near form
- Address common objections in FAQ

**CTA & Routing**
- Test demo button CTAs ("Book Your Demo" vs. "Schedule 15-Min Call")
- Offer on-demand demo alongside live option
- Personalize demo page messaging based on visitor data
- Remove navigation to reduce distractions
- Optimize routing: calendar link for qualified, self-serve for others

---

### Resource/Blog Page Experiments

**Content CTAs**
- Add floating or sticky CTAs on blog posts
- Test inline CTAs within content vs. end-of-post only
- Show estimated reading time
- Add related resources at end of article
- Test gated vs. free content strategies

**Resource Section**
- Optimize resource section navigation and filtering
- Add search functionality
- Highlight featured or popular resources
- Test grid vs. list view layouts
- Create resource bundles by topic

---

## Questions to Ask the User

If you need more context, ask:

1. What's your current conversion rate and goal?
2. Where is traffic coming from?
3. What does your signup/purchase flow look like after this page?
4. Do you have any user research, heatmaps, or session recordings?
5. What have you already tried?

---

---

## Automation

### Scroll Depth Tracker (JS)
Snippet to track how far users scroll (to see if they read your copy):

```javascript
let maxScroll = 0;
window.addEventListener('scroll', () => {
    const scrollPercent = (window.scrollY + window.innerHeight) / document.body.scrollHeight * 100;
    if (scrollPercent > maxScroll) {
        maxScroll = Math.floor(scrollPercent);
        // console.log(`User scrolled ${maxScroll}%`);
    }
});

// Send to analytics on exit
window.addEventListener('beforeunload', () => {
    // navigator.sendBeacon('/analytics', JSON.stringify({ scrollDepth: maxScroll }));
});
```

### A/B Test Variant Switcher (JS)
Simple logic for client-side testing:

```javascript
const variant = Math.random() < 0.5 ? 'A' : 'B';

if (variant === 'B') {
    document.querySelector('h1').innerText = "New Headline Optimization";
    document.querySelector('.cta-button').style.backgroundColor = 'green';
}

console.log(`User assigned to Variant ${variant}`);
```

---

## Hỗ trợ tiếng Việt

### Tóm tắt kỹ năng
Skill này giúp tối ưu hóa tỷ lệ chuyển đổi (Conversion Rate Optimization - CRO) cho các trang marketing: trang chủ, landing page, trang giá, blog...

### Quy trình CRO
1.  **Chẩn đoán**: Tìm điểm yếu (tỷ lệ thoát cao, không click CTA).
2.  **Giả thuyết**: Tại sao user không mua? (Giá cao? Không tin tưởng? Thông điệp khó hiểu?).
3.  **Thử nghiệm**: Thay đổi tiêu đề, màu nút, bố cục để kiểm chứng.

### Ví dụ Prompt bằng tiếng Việt
- "Phân tích trang landing page này và chỉ ra 3 điểm cần cải thiện để tăng tỷ lệ đăng ký."
- "Viết lại tiêu đề trang chủ để hấp dẫn hơn với đối tượng khách hàng doanh nghiệp."
- "Đề xuất bố cục cho trang báo giá SaaS có 3 gói dịch vụ."

---

---

## Project Integration (SEO Workflow Step 6)

- **Input**: `content-plan.xlsx` (from Step 5)
- **Output**: `projects/[project-name]/content/*.md`
- **Action**: Bulk generate content drafts based on the Excel plan.
- **Deep Content**: Does not just write generic text. Uses the "Expert Role" column to tailor tone and depth.
- **Internal Linking**: Automatically inserts placeholders for links defined in the plan.

### Python Script: Batch Generate Content
```python
import os
import pandas as pd
import time

def process_content_batch(project_path, excel_path, batch_size=5):
    """Reads content plan and generates MD files in batches."""
    
    if not os.path.exists(excel_path):
        print("❌ Content Plan Excel not found.")
        return

    df = pd.read_excel(excel_path)
    content_dir = os.path.join(project_path, "content")
    if not os.path.exists(content_dir): os.makedirs(content_dir)
    
    # Filter for items not yet created (simple check)
    # In real app, check file existence
    
    print(f"📖 Processing batch of {batch_size} articles...")
    
    count = 0
    for index, row in df.iterrows():
        if count >= batch_size: break
        
        slug = row['URL Slug']
        filename = f"{slug}.md"
        filepath = os.path.join(content_dir, filename)
        
        if os.path.exists(filepath):
            continue # Skip existing
            
        print(f"✍️ Writing: {row['Title']} (Role: {row['Role']})")
        
        # Simulate Content Generation
        # prompt = f"Act as {row['Role']}. Write a {row['Intent']} article about {row['Main Keyword']}..."
        
        md_content = f"""---
title: {row['Title']}
keyword: {row['Main Keyword']}
intent: {row['Intent']}
---

# {row['Title']}

*(Generated by {row['Role']})*

## Introduction
Content goes here...

## Key Insights
...

## Internal Links
- {row['Internal Links']}
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        count += 1
        time.sleep(0.5) # Simulate pause
        
    print(f"✅ Generated {count} files in {content_dir}")
```

---

## Related Skills

- **signup-flow-cro**: If the issue is in the signup process itself, not the page leading to it
- **form-cro**: If forms on the page need optimization
- **popup-cro**: If considering popups as part of the conversion strategy
- **copywriting**: If the page needs a complete copy rewrite rather than CRO tweaks
- **ab-test-setup**: To properly test recommended changes
