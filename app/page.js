"use client";

import Image from "next/image";
import { useState } from "react";

const services = {
  wash: {
    title: "舒缓洗护",
    text: "适合日常清洁、换季掉毛和外出后深度清洁。全程使用温和低敏洗护品，配合低风噪烘干，减少紧张感。",
    image:
      "https://images.unsplash.com/photo-1591946614720-90a587da4a36?auto=format&fit=crop&w=1200&q=82",
    alt: "美容师正在温柔照顾宠物",
    items: ["皮肤状态观察与毛结梳开", "耳道、脚底、肛门腺基础护理", "可视化吹干与护理记录"],
    time: "约 35 - 70 分钟",
    price: "¥88 起",
  },
  trim: {
    title: "精修造型",
    text: "适合需要脸部轮廓、四肢线条和尾部比例整理的宠物。造型前先沟通生活习惯，修得好看，也方便日常打理。",
    image:
      "https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=1200&q=82",
    alt: "修剪后坐在室内的宠物",
    items: ["脸圆、腿直、尾型三段式沟通", "眼周、嘴边、脚底细节修剪", "完成后拍照记录下次参考"],
    time: "约 60 - 120 分钟",
    price: "¥158 起",
  },
  care: {
    title: "皮毛护理",
    text: "针对干燥、打结、静电和换毛期毛量管理。通过护毛、分层梳通和吹干角度，让毛发更蓬松顺滑。",
    image:
      "https://images.unsplash.com/photo-1560807707-8cc77767d783?auto=format&fit=crop&w=1200&q=82",
    alt: "毛发蓬松的宠物近景",
    items: ["毛结等级评估与梳通建议", "低刺激护毛与静电管理", "换毛期浮毛清理"],
    time: "约 50 - 100 分钟",
    price: "¥128 起",
  },
  kitten: {
    title: "幼宠适应",
    text: "适合第一次洗护或对新环境紧张的幼宠。用更短、更温和的步骤建立安全感，为之后的固定护理打基础。",
    image:
      "https://images.unsplash.com/photo-1517451330947-7809dead78d5?auto=format&fit=crop&w=1200&q=82",
    alt: "幼宠在明亮室内放松休息",
    items: ["先闻嗅熟悉环境再护理", "低水压、短时吹干、分段休息", "给家长反馈适应进度"],
    time: "约 30 - 60 分钟",
    price: "¥98 起",
  },
};

const serviceTabs = [
  ["wash", "舒缓洗护"],
  ["trim", "精修造型"],
  ["care", "皮毛护理"],
  ["kitten", "幼宠适应"],
];

function PawIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none">
      <path
        d="M8.5 11.5c1.2 0 2.1 1.2 2.1 2.6 0 1.5-.9 2.7-2.1 2.7s-2.1-1.2-2.1-2.7c0-1.4.9-2.6 2.1-2.6Zm7 0c1.2 0 2.1 1.2 2.1 2.6 0 1.5-.9 2.7-2.1 2.7s-2.1-1.2-2.1-2.7c0-1.4.9-2.6 2.1-2.6Z"
        fill="currentColor"
      />
      <path
        d="M7.2 8.4c.9-.2 1.8.6 2.1 1.7.2 1.1-.3 2.1-1.2 2.3-.9.2-1.8-.6-2.1-1.7-.2-1.1.3-2.1 1.2-2.3Zm9.6 0c.9.2 1.4 1.2 1.2 2.3-.3 1.1-1.2 1.9-2.1 1.7-.9-.2-1.4-1.2-1.2-2.3.3-1.1 1.2-1.9 2.1-1.7ZM12 7c1 0 1.8 1 1.8 2.2S13 11.4 12 11.4s-1.8-1-1.8-2.2S11 7 12 7Zm0 9.1c2.5 0 4.7 1.2 4.7 2.9 0 1.1-.9 1.7-2 1.2a6 6 0 0 0-5.4 0c-1.1.5-2-.1-2-1.2 0-1.7 2.2-2.9 4.7-2.9Z"
        fill="currentColor"
      />
    </svg>
  );
}

function CalendarIcon() {
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path
        d="M8 2v4M16 2v4M3.5 9.2h17M5.5 4.5h13a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2v-12a2 2 0 0 1 2-2Z"
        stroke="currentColor"
        strokeWidth="1.8"
        strokeLinecap="round"
      />
    </svg>
  );
}

function CheckIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path
        d="m5 12 4 4L19 6"
        stroke="currentColor"
        strokeWidth="2.2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}

export default function Home() {
  const [activeService, setActiveService] = useState("wash");
  const [quickNote, setQuickNote] = useState("");
  const [appointmentNote, setAppointmentNote] = useState("");
  const service = services[activeService];

  function submitQuickForm(event) {
    event.preventDefault();
    setQuickNote("已为你保留意向时段，稍后会有门店顾问联系确认。");
    event.currentTarget.reset();
  }

  function submitAppointmentForm(event) {
    event.preventDefault();
    setAppointmentNote("预约信息已记录。正式到店前，我们会先电话确认护理细节。");
    event.currentTarget.reset();
  }

  return (
    <div className="page">
      <header className="nav">
        <div className="nav-inner">
          <a className="brand" href="#top" aria-label="暖爪宠物洗护店首页">
            <span className="brand-mark" aria-hidden="true">
              <PawIcon />
            </span>
            暖爪洗护
          </a>
          <nav className="nav-links" aria-label="页面导航">
            <a href="#services">洗护服务</a>
            <a href="#packages">护理套餐</a>
            <a href="#reviews">顾客评价</a>
            <a href="#guide">到店指引</a>
            <a href="#appointment">门店预约</a>
          </nav>
          <div className="nav-actions">
            <a className="primary-button" href="#appointment">
              立即预约
            </a>
            <a className="icon-button" href="#appointment" aria-label="预约">
              <CalendarIcon />
            </a>
          </div>
        </div>
      </header>

      <main id="top">
        <section className="hero" aria-label="暖爪宠物洗护店介绍">
          <div className="section-inner hero-grid">
            <div>
              <div className="eyebrow">低应激洗护 · 透明护理流程</div>
              <h1>把洗澡这件事，变成它愿意来的小约会</h1>
              <p className="hero-copy">
                暖爪宠物洗护为猫狗提供洗浴、修剪、皮毛护理和基础健康观察。独立烘干间、可视化护理台、用品一宠一消毒，让家长放心，也让毛孩子舒服。
              </p>
              <div className="hero-actions">
                <a className="primary-button" href="#appointment">
                  预约到店护理
                </a>
                <a className="secondary-button" href="#packages">
                  查看套餐价格
                </a>
              </div>
              <div className="stats" aria-label="门店数据">
                <div className="stat">
                  <strong>4.9</strong>
                  <span>顾客平均评分</span>
                </div>
                <div className="stat">
                  <strong>35min</strong>
                  <span>小型犬基础洗护</span>
                </div>
                <div className="stat">
                  <strong>1v1</strong>
                  <span>专属美容师服务</span>
                </div>
              </div>
            </div>

            <aside className="hero-panel" aria-label="快速预约">
              <form className="booking-card quick-form" onSubmit={submitQuickForm}>
                <div className="booking-head">
                  <strong>今天可预约</strong>
                  <span className="open-badge">10:00 - 21:00</span>
                </div>
                <div className="field-row">
                  <input aria-label="宠物昵称" name="pet" placeholder="宠物昵称" />
                  <select aria-label="宠物类型" name="type" defaultValue="小型犬">
                    <option>小型犬</option>
                    <option>中大型犬</option>
                    <option>短毛猫</option>
                    <option>长毛猫</option>
                  </select>
                </div>
                <div className="field-row">
                  <select aria-label="护理项目" name="service" defaultValue="基础洗护">
                    <option>基础洗护</option>
                    <option>精修造型</option>
                    <option>皮毛护理</option>
                    <option>幼宠适应洗</option>
                  </select>
                  <select aria-label="预约时间" name="time" defaultValue="今天 14:00">
                    <option>今天 14:00</option>
                    <option>今天 16:30</option>
                    <option>明天 11:00</option>
                    <option>周末 10:30</option>
                  </select>
                </div>
                <button className="primary-button" type="submit">
                  锁定预约位
                </button>
                <p className="form-note" aria-live="polite">
                  {quickNote}
                </p>
              </form>
            </aside>
          </div>
        </section>

        <section id="services">
          <div className="section-inner">
            <div className="section-title">
              <h2>按性格和毛况安排护理</h2>
              <p>
                不是把每只宠物塞进同一套流程。到店先观察情绪、毛结、皮肤和耳道状态，再决定水温、吹干方式和修剪节奏。
              </p>
            </div>

            <div className="service-tabs" role="tablist" aria-label="服务分类">
              {serviceTabs.map(([key, label]) => (
                <button
                  className={`service-tab${activeService === key ? " is-active" : ""}`}
                  type="button"
                  key={key}
                  onClick={() => setActiveService(key)}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="service-layout">
              <div className="service-photo">
                <Image src={service.image} alt={service.alt} fill sizes="(max-width: 920px) 100vw, 56vw" />
              </div>
              <article className="service-detail">
                <div>
                  <h3>{service.title}</h3>
                  <p>{service.text}</p>
                  <ul className="check-list">
                    {service.items.map((item) => (
                      <li key={item}>
                        <CheckIcon />
                        {item}
                      </li>
                    ))}
                  </ul>
                </div>
                <div className="price-line">
                  <span>{service.time}</span>
                  <strong>{service.price}</strong>
                </div>
              </article>
            </div>
          </div>
        </section>

        <section className="packages" id="packages">
          <div className="section-inner">
            <div className="section-title">
              <h2>常用套餐</h2>
              <p>价格会按体型、毛量和毛结情况微调，到店评估后再确认，不做隐形加项。</p>
            </div>
            <div className="package-grid">
              <article className="package-card">
                <div>
                  <h3>基础清爽</h3>
                  <p>适合短毛、日常清洁和固定周期洗护。</p>
                  <ul>
                    <li>洗浴、吹干、梳毛</li>
                    <li>耳部清洁、指甲修剪</li>
                    <li>脚底毛和腹底毛整理</li>
                  </ul>
                </div>
                <div className="package-price">
                  <span>小型犬 / 猫</span>
                  <strong>¥88</strong>
                </div>
              </article>
              <article className="package-card featured">
                <div>
                  <h3>蓬松焕新</h3>
                  <p>适合长毛、换毛期和需要蓬松造型的宠物。</p>
                  <ul>
                    <li>深层洗护与护毛素</li>
                    <li>分层梳通、低温烘干</li>
                    <li>脸部、尾部、四肢精修</li>
                  </ul>
                </div>
                <div className="package-price">
                  <span>热门选择</span>
                  <strong>¥168</strong>
                </div>
              </article>
              <article className="package-card">
                <div>
                  <h3>敏感安抚</h3>
                  <p>给怕水、怕吹风、初次到店的毛孩子留出更多适应时间。</p>
                  <ul>
                    <li>预约前性格沟通</li>
                    <li>独立空间慢速护理</li>
                    <li>护理后反馈情绪表现</li>
                  </ul>
                </div>
                <div className="package-price">
                  <span>专属时段</span>
                  <strong>¥128</strong>
                </div>
              </article>
            </div>
          </div>
        </section>

        <section id="reviews">
          <div className="section-inner">
            <div className="section-title">
              <h2>洗完不只干净，还要放松</h2>
              <p>我们会把护理前后的状态、发现的问题和下次护理建议整理给家长，方便持续照顾。</p>
            </div>
            <div className="gallery-strip">
              <figure className="gallery-main">
                <Image
                  src="https://images.unsplash.com/photo-1583511655826-05700d52f4d9?auto=format&fit=crop&w=1200&q=82"
                  alt="洗护后状态放松的宠物"
                  fill
                  sizes="(max-width: 920px) 100vw, 54vw"
                />
              </figure>
              <article className="review-card">
                <div className="review-image">
                  <Image
                    src="https://images.unsplash.com/photo-1583337130417-3346a1be7dee?auto=format&fit=crop&w=900&q=82"
                    alt="宠物护理用品和美容台"
                    fill
                    sizes="(max-width: 920px) 100vw, 46vw"
                  />
                </div>
                <div className="review-body">
                  <p className="quote">
                    “以前洗澡回来会躲半天，这次进门先喝水再睡觉。美容师还标出了耳朵需要观察的地方，很细。”
                  </p>
                  <p className="review-meta">栗子家长 · 长毛猫 · 蓬松焕新套餐</p>
                </div>
              </article>
            </div>
          </div>
        </section>

        <section className="store-guide" id="guide">
          <div className="section-inner">
            <div className="section-title">
              <h2>到店路线和环境</h2>
              <p>把地图、路线标志和店内环境放在一起，第一次来的家长也能很快找到门店。</p>
            </div>
            <div className="guide-carousel" aria-label="门店地图指引轮播图">
              <figure className="guide-slide">
                <div className="guide-image">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src="/carousel_output/shiquan-01-map-guide.png?v=pin-road"
                    alt="门店地图指引"
                    width={1080}
                    height={1440}
                  />
                </div>
                <figcaption className="guide-caption">
                  <strong>地图指引</strong>
                  <span>三元坊地铁站到十全街 880 号</span>
                </figcaption>
              </figure>
              <figure className="guide-slide">
                <div className="guide-image">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src="/carousel_output/shiquan-02-route-steps.png?v=pin-road"
                    alt="到店路线步骤"
                    width={1080}
                    height={1440}
                  />
                </div>
                <figcaption className="guide-caption">
                  <strong>路线标志</strong>
                  <span>3 号东北口出站后步行约 350 米</span>
                </figcaption>
              </figure>
              <figure className="guide-slide">
                <div className="guide-image">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src="/carousel_output/shiquan-03-store-info.png?v=pin-road"
                    alt="店内环境"
                    width={1080}
                    height={1440}
                  />
                </div>
                <figcaption className="guide-caption">
                  <strong>店内环境</strong>
                  <span>十全街沿线门店，到店前可电话确认</span>
                </figcaption>
              </figure>
            </div>
          </div>
        </section>

        <section className="appointment" id="appointment">
          <div className="section-inner appointment-layout">
            <div>
              <div className="section-title">
                <h2>预约到店</h2>
                <p>留下基础信息后，我们会按宠物体型、毛量和性格预留合适时段。</p>
              </div>
              <div className="info-block">
                <div className="info-item">
                  <strong>门店地址</strong>
                  <p>姑苏区十全街 880 号，三元坊地铁站 3 号东北口步行约 350 米</p>
                </div>
                <div className="info-item">
                  <strong>营业时间</strong>
                  <p>周一至周日 10:00 - 21:00，建议提前 1 天预约周末时段。</p>
                </div>
                <div className="info-item">
                  <strong>到店提醒</strong>
                  <p>请携带牵引绳或航空箱。皮肤病、术后恢复、严重攻击行为需提前告知。</p>
                </div>
              </div>
            </div>

            <form className="appointment-form" onSubmit={submitAppointmentForm}>
              <div className="field-row">
                <input name="name" aria-label="您的称呼" placeholder="您的称呼" />
                <input name="phone" aria-label="联系电话" placeholder="联系电话" />
              </div>
              <div className="field-row">
                <input name="petName" aria-label="宠物昵称" placeholder="宠物昵称" />
                <select name="petType" aria-label="宠物类型" defaultValue="小型犬">
                  <option>小型犬</option>
                  <option>中大型犬</option>
                  <option>短毛猫</option>
                  <option>长毛猫</option>
                </select>
              </div>
              <div className="field-row">
                <select name="package" aria-label="套餐" defaultValue="基础清爽">
                  <option>基础清爽</option>
                  <option>蓬松焕新</option>
                  <option>敏感安抚</option>
                  <option>到店后再评估</option>
                </select>
                <select name="date" aria-label="预约日期" defaultValue="今天">
                  <option>今天</option>
                  <option>明天</option>
                  <option>本周末</option>
                  <option>下周工作日</option>
                </select>
              </div>
              <textarea
                name="message"
                aria-label="备注"
                placeholder="宠物年龄、体重、性格或需要特别注意的地方"
              />
              <button className="primary-button" type="submit">
                提交预约信息
              </button>
              <p className="form-note" aria-live="polite">
                {appointmentNote}
              </p>
            </form>
          </div>
        </section>
      </main>

      <footer className="footer">
        <div className="footer-inner">
          <p>
            <strong>暖爪宠物洗护店</strong> · 一宠一消毒 · 可视化护理 · 会员寄养合作咨询
          </p>
          <p>电话 021-8808-0626</p>
        </div>
      </footer>

      <a className="primary-button floating-book" href="#appointment">
        预约
      </a>
    </div>
  );
}
