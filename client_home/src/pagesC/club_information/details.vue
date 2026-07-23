<template>
  <view id="page_diy_details" class="page_diy_details page_club_information_details" :style="{ paddingTop: vuex_custom_bar_height + 'px', paddingBottom: vuex_safe_area_bottom + 'px',}">
    <tn-nav-bar>社团信息</tn-nav-bar>
    <view class="page_diy page_club_information" id="club_information_details">
            <view class="warp cover_wrapper" v-if="$check_field('get', 'cover_image')">
        <image class="diy_img diy-image" :src="$fullImgUrl(obj['cover_image'])"/>
      </view>
          
										      <view class="warp info-wrapper">
        <view class="container-fluid">
          <view class="row">
              <view v-if="$check_field('get', 'organization_name')" class="info-item  field_text ">
                <view class="diy_title">
                  <span>社团名称</span>
                </view>
                    <view class="diy_field diy_text">
                  <span>
                                          {{ obj["organization_name"] }}                                      </span>
                </view>
                </view>
                <view v-if="$check_field('get', 'club_type')" class="info-item  field_text ">
                <view class="diy_title">
                  <span>社团类型</span>
                </view>
                    <view class="diy_field diy_text">
                  <span>
                                          {{ obj["club_type"] }}                                      </span>
                </view>
                </view>
                  <view v-if="$check_field('get', 'community_users')" class="info-item  field_text ">
                <view class="diy_title">
                  <span>社团用户</span>
                </view>
                    <view class="diy_field diy_uid">
                  {{ get_user_community_users(obj['community_users']) }}
                </view>
                </view>
                <view v-if="$check_field('get', 'date_of_establishment')" class="info-item field_time ">
                <view class="diy_title">
                  <span>成立日期</span>
                </view>
                    <view class="diy_field diy_date">
                  <span>
                                          {{ $toTime(obj['date_of_establishment'], 'yyyy-MM-dd') }}
                                      </span>
                </view>
                </view>
                <view v-if="$check_field('get', 'new_requirements')" class="info-item field_text ">
                <view class="diy_title">
                  <span>招新要求</span>
                </view>
                    <view class="diy_field diy_desc">
                  <span>
                      {{ obj["new_requirements"] }}
                  </span>
                </view>
                </view>
                <view v-if="$check_field('get', 'community_profile')" class="info-item field_text ">
                <view class="diy_title">
                  <span>社团简介</span>
                </view>
                    <view class="diy_field diy_html">
                  <rich-text class="rich_text" :nodes="obj['community_profile']"></rich-text>
                </view>
                </view>
            </view>
        </view>
        <view class="row count">
              <view class="praise view">
              <span>点赞</span>
              <span>{{ obj["praise_len"] }}</span>
            </view>
  
  
          </view>
      </view>

	<view class="kb-row">


        <view class="kb-wrap">
                  <view class="me-btn" v-if="$check_action('/application_to_join_the_league/edit', 'add') && !application_to_join_the_league_limit && !application_to_join_the_league_status_limit" @click="to_form('/pagesC/application_to_join_the_league/edit')">
            申请
          </view>
            </view>
    	</view>


      <!-- 评论区列表 -->
      <view class="comment-title">评论区</view>
      <list_comment :list="list_comment" @refresh="get_comment" :self="isSelf"></list_comment>

      <view :style="'height: 100rpx'"></view>
      <view class="footer" :style="{ paddingBottom: vuex_safe_area_bottom + 'px' }">
        <view class="footer-wrap">
              <view class="go-comment" @click="goComment('/pagesB/comment/edit?source_table=club_information&source_field=club_information_id&source_id=' + obj['club_information_id'])">
            评论点什么...
          </view>
    
              <view class="more">
                    <view class="more-item praise" @click="change_praise()">
              <text class="iconfont icon-praise iconfont--active" v-if="state_praise"></text>
              <text class="iconfont icon-praise" v-else></text>
              <text>点赞</text>
            </view>
        
                    <view class="more-item collect" @click="change_collect()">
              <text :class="{iconfont: true, 'icon-collect': true, 'iconfont--active': state_collect,}"></text>
              <text>收藏</text>
            </view>
        
                  </view>
            </view>
      </view>


    </view>
  </view>
</template>

<script>
  import list_comment from '@/components/diy/list_comment.vue';
  import mixin from '@/libs/mixins/page.js';

  export default {
    mixins: [mixin],
    components: {
      list_comment,
    },
    data() {
      return {
        url_get_obj: '~/api/club_information/get_obj?',
        field: 'club_information_id',
        query: {
                club_information_id: 0,
        },
        // 商品详情初始化
        obj: {
          club_information_id: 0,
              organization_name: "",
                  club_type: "",
                  cover_image: "",
                  community_users: 0,
                  date_of_establishment: "",
                  new_requirements: "",
                  community_profile: "",
              praise_len: 0,
          collect_len: 0,
					  
		  application_to_join_the_league_limit_times: 0,	// 申请限制次数
				  source_table: '', // 来源表名
		  source_field: '', // 来源字段名
		  source_user_id: 0, // 来源用户ID
	      create_by: 0, // 创建用户ID
        },
        // 点赞状态
        state_praise: false,
        // 点赞
        praise: 0,
        // 收藏
        collect: 0,
        // 收藏状态
        state_collect: false,
        // 评论列表初始化
        list_comment: [],
                // 用户列表
        list_user_community_users: [],
        							application_to_join_the_league_limit: false,
				application_to_join_the_league_status_limit: false,
			      };
    },
    methods: {
    // #ifdef MP-WEIXIN
    preview_file(flie) {
      uni.downloadFile({
        url: flie,
        success: function (res) {
          var filePath = res.tempFilePath;
          uni.openDocument({
            filePath: filePath,
            showMenu: true,
            success: function (res) {
              console.log('打开文档成功');
            }
          });
        }
      });
    },
    // #endif
      goComment(path) {
        if (this.$check_action('/comment/list', 'add')) {
          this.$navTo(path);
        } else {
          this.$toast('暂无权限');
        }
      },
      openUrl(url) {
        uni.navigateTo({
          url: `/pages/webview/webview?url=${url}`,
        });
      },
      /**
       * 获取点赞
       * @param {Object} obj
       */
      get_praise(obj) {
        var user_id = this.user.user_id;

        this.obj.praise_len = 0;

        this.$get(
            '~/api/praise/count',
            {
              source_table: 'club_information',
              source_field: 'club_information_id',
              source_id: obj['club_information_id'],
            },
            (res) => {
              if (res.result || res.result === 0) {
                this.praise = res.result;
                this.obj.praise_len = res.result;
                console.log('点赞数：', res.result);
              } else if (res.error) {
                this.$toast(res.error.message);
                console.error(res.error);
              }
            }
        );

        this.$get(
            '~/api/praise/count',
            {
              source_table: 'club_information',
              source_field: 'club_information_id',
              source_id: obj['club_information_id'],
              user_id,
            },
            (res) => {
              if (res.result || res.result === 0) {
                this.state_praise = res.result ? true : false;
                console.log('点赞状态：', this.state_praise);
              } else if (res.error) {
                this.$toast(res.error.message);
                console.error(res.error);
              }
            }
        );
      },

      /**
       * 改变点赞数
       */
      change_praise() {
        var user_id = this.userInfo.user_id;

        var query = {
          source_table: 'club_information',
          source_field: 'club_information_id',
          source_id: this.obj['club_information_id'],
          user_id,
        };

        var _this = this;
        _this.obj.praise_len = parseInt(_this.obj.praise_len);
        // 点赞状态
        if (this.state_praise) {
          this.state_praise = false;
          this.$get('~/api/praise/del', query, (res) => {
            if (res.result) {
              var praise_len = _this.obj.praise_len - 1;
              this.$post('~/api/club_information/set?club_information_id=' + _this.obj['club_information_id'],
                  {praise_len},(res) => {
                    if (res.result) {
                      _this.obj.praise_len = praise_len;
                      console.log('添加点赞数状态：', res.result);
                    } else if (res.error) {
                      console.error(res.error);
                    }
                  }
              );
              this.$toast('取消点赞');
            } else if (res.error) {
              this.$toast(res.error.message);
              console.error(res.error);
            }
          });
        } else {
                                    query.title = this.obj.organization_name
                                                                                                          query.img = this.obj.cover_image
                                                                                                                                                                        this.state_praise = true;
          this.$post('~/api/praise/add?', query, (res) => {
            if (res.result) {
              var praise_len = _this.obj.praise_len + 1;
              this.$post('~/api/club_information/set?club_information_id=' + _this.obj['club_information_id'],
                  {praise_len},(res) => {
                    if (res.result) {
                      _this.obj.praise_len = praise_len;
                      console.log('添加点赞数状态：', res.result);
                    } else if (res.error) {
                      console.error(res.error);
                    }
                  }
              );
                          this.$toast('点赞成功');
            } else if (res.error) {
              this.$toast(res.error.message);
              console.error(res.error);
            }
          });
        }
      },
      /**
       * 初始化收藏状态
       * @param {Object} obj
       */
      get_collect(obj) {
        var user_id = this.user.user_id;

        var query = {
          source_table: 'club_information',
          source_field: 'club_information_id',
          source_id: obj['club_information_id'],
          user_id,
        };

        this.$get('~/api/collect/count', query, (res) => {
          if (res.result || res.result === 0) {
            var bl = res.result ? true : false;
            this.state_collect = bl;
            console.log('收藏状态：' + bl);
          } else if (res.error) {
            console.error(res.error);
          }
        });
      },

      /**
       * 改变收藏状态
       */
      change_collect() {
        if (!this.$check_action('/collect/list', 'add')) {
          this.$toast('暂无权限');
          return;
        }
        var user_id = this.user.user_id;

        var query = {
          source_table: 'club_information',
          source_field: 'club_information_id',
          source_id: this.obj['club_information_id'],
          user_id,
        };

        // 收藏状态
		var _this = this;
        if (this.state_collect) {
          this.state_collect = false;
          this.$get('~/api/collect/del', query, (res) => {
            if (res.result) {
			  var collect_len = _this.obj.collect_len - 1;
			  this.$post('~/api/club_information/set?club_information_id=' + _this.obj['club_information_id'],
			      {collect_len},(res) => {
			        if (res.result) {
			          _this.obj.collect_len = collect_len;
			          console.log('添加收藏数状态：', res.result);
			        } else if (res.error) {
			          console.error(res.error);
			        }
			      }
			  );
              this.$toast('取消收藏');
            } else if (res.error) {
              this.$toast(res.error.message);
              console.error(res.error);
            }
          });
        } else {
          this.state_collect = true;
              query.title = this.obj.organization_name
                                  query.img = this.obj.cover_image
                                              this.$post('~/api/collect/add?', query, (res) => {
            if (res.result) {
			  var collect_len = _this.obj.collect_len + 1;
			  this.$post('~/api/club_information/set?club_information_id=' + _this.obj['club_information_id'],
			      {collect_len},(res) => {
			        if (res.result) {
			          _this.obj.collect_len = collect_len;
			          console.log('添加收藏数状态：', res.result);
			        } else if (res.error) {
			          console.error(res.error);
			        }
			      }
			  );
                          this.$toast('收藏成功');
            } else if (res.error) {
              this.$toast(res.error.message);
              console.error(res.error);
            }
          });
        }
      },
      /**
       * 获取评论
       * @param {Object} obj
       */
      get_comment(obj) {
		if(obj == undefined){
			obj = this.obj
		}
        var query = {
          source_table: 'club_information',
          source_field: 'club_information_id',
          source_id: obj['club_information_id'],
          orderby: 'create_time desc',
          reply_to_id: '0',
          like: 0,
        };
        this.$get('/comment/get_list', query, (json) => {
          if (json.result) {
            var list_comment = json.result.list;
            list_comment.map((o) => {
              o.list_reply = [];
            });
            this.add_reply(obj, list_comment).then((list) => {
              this.list_comment = list;
            });
          }
        });
      },
      /**
       * @param { Array } list 评论列表
       * 添加回复到评论列表
       */
      add_reply(obj, list) {
        return new Promise((resolve) => {
          for (let idx = 0; idx < list.length; idx++) {
            const obj = list[idx];
            this.$get('/comment/get_list',
                {
                  source_table: 'club_information',
                  source_field: 'club_information_id',
                  source_id: obj['club_information_id'],
                  orderby: 'create_time desc',
                  reply_to_id: obj.comment_id,
                  like: 0,
                },
                (res) => {
                  if (res.result) {
                    obj.list_reply = res.result.list;
                  }
                }
            );
          }
          resolve(list);
        }).catch((e) => {
        });
      },
      /**
       * 获取对象之后
       * @param {Object} json 结果对象
       */
      get_obj_after(json) {
        // 判断是否获取到数据
        if (this.obj) {
          var obj = this.obj;
          // 获取点赞数
          this.get_praise(obj);
          // 初始化收藏状态
          this.get_collect(obj);
          // 获取评论
          this.get_comment(obj);
					  // 获取申请限制
		  this.get_application_to_join_the_league_limit(json.result.obj);
		    // 判断状态限制
    this.get_obj_status_limit();
	                                    }
      },
                                  /**
       * 获取社团用户用户列表
       */
      async get_list_user_community_users() {
        var json = await this.$get("~/api/user/get_list?user_group=社团用户");
        if(json.result && json.result.list){
          this.list_user_community_users = json.result.list;
        }
        else if(json.error){
          console.error(json.error);
        }
      },
      get_user_community_users(id){
        let obj = this.list_user_community_users;
        let ret = "";
        for(let i=0;i<obj.length;i++){
          if(obj[i].user_id==id){
            ret = obj[i].nickname+"-"+obj[i].username;
          }
        }
        return ret;
      },
                                			  get_application_to_join_the_league_limit(obj){
	  	let param = {
	  		source_table: "club_information",
	  		source_id: obj.club_information_id,
	  		source_user_id: this.user.user_id
	  	};
      let limit = Number(obj.application_to_join_the_league_limit_times);
	  	if(limit > 0){
	  		this.$get("~/api/application_to_join_the_league/count",param,(result)=>{
	  			if(result){
	  				if(result.result >= limit){
	  					this.application_to_join_the_league_limit = true;
	  				}else{
	  					this.application_to_join_the_league_limit = false;
	  				}
	  			}
	  		})
	  	}else{
	  		this.application_to_join_the_league_limit = false;
	  	}
		this.obj.source_table = param.source_table;
		this.obj.source_id = param.source_id;
		this.obj.source_user_id = param.source_user_id;
	  },
	  get_obj_status_limit(json, func) {
		  	},
	    },
    created() {
                      this.get_list_user_community_users();
                    },

    mounted() {
    },
    onShow() {
    },
    computed: {
      isSelf() {
        return (this.obj.create_by === this.userInfo.user_id) || this.userInfo.user_group == '管理员';
      }
    },
  };
</script>

<style lang="scss" scoped>
  @import 'styles/pagesC/index.scss';
  .score_statistics_chart {
    display: flex;
    padding: 0 10px;
  }
  .score_num_text {
    font-size: 24px;
    margin-right: 5px;
  }
  .score_person_num {
    font-size: 12px;
    color: #6195bd;
    text-align: left;
  }
  .user_box {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .user_avatar {
    width: 40px !important;
    height: 40px !important;
    border-radius: 100%;
    margin-right: 10px
  }

  .user_info {
    display: flex;
    flex-direction: column;
    margin-right: 20px;
  }

  .user_nickname {
    font-size: 16px;
    color: #333;
    margin-bottom: 5px;
  }
  .user_fans {
    font-size: 12px;
    color: #999;
  }

  .item-btn {
    height: 26px;
    padding: 0 20px;
    border-radius: 4px;
    margin-right: 6px;
  }
  .item-btn-radius {
    height: 26px;
    padding: 0 10px;
    border-radius: 26px;
    margin-right: 6px;
    font-size: 12px;
  }
  .plain {
    color: #0079fe;
    background-color: transparent;
    border: 1px solid #0079fe;
  }

  .chek-box {
    width: 100%;
    margin-top: 20rpx;
    padding: 1.5rpx 1rpx;
    box-sizing: border-box;
  }

  .check-item-list .check-item-li .check-item {
    width: 100%;
    height: 80rpx;
    padding: 0 10rpx;
    margin: 10rpx 0;
    display: flex;
    flex-direction: row;
    align-items: center;
    border: 1rpx solid #ccc;
  }

  .check-item-list .check-item-li .check-item .image-container {
    width: 70rpx;
    height: 70rpx;
    margin-right: 20rpx;
  }

  .check-item-list .check-item-li .check-item .check-item-title > p:nth-child(1) {
    font-size: 20rpx;
  }

  .check-item-list .check-item-li .check-item .check-item-title > div {
    margin-top: 10rpx;
  }

  .check-item-list .check-item-li .check-item-form {
    padding: 10rpx 0;
  }

  .check-item-list .check-item-li .check-item-form form .el-form-item {
    margin-bottom: 15rpx;
  }

  .check-item-complete {
    border: 1px solid #007bff !important;
    overflow: hidden;
    position: relative;

    &::before {
      content: '';
      position: absolute;
      right: 0;
      top: 0;
      border: 15rpx solid #007bff;
      border-bottom-color: transparent;
      border-left-color: transparent;
    }

    &::after {
      content: '';
      width: 8rpx;
      height: 4rpx;
      position: absolute;
      right: 3rpx;
      top: 3rpx;
      border: 2rpx solid #fff;
      border-bottom-color: transparent;
      border-left-color: transparent;
      transform: rotate(135deg);
    }
  }

  .check-box .check-box-title {
    font-size: 18px;
    font-weight: bold;
    margin-bottom: 15rpx;
  }
  .check-box-desc img{
    width: 100%;
  }
  .check-progress {
    width: 100%;
    display: flex;
    flex-direction: row;
    align-items: center;
    justify-content: start;
  }
</style>